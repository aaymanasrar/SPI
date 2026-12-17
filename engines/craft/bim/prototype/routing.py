"""Route the proposed ELV devices back to their head-ends, check for clashes,
and review the whole layout against the rules library — then correct what a
rule says how to correct, and say plainly what it could not.

Everything here is a PROPOSAL on top of a proposal: the head-end rooms, the
routes and the cable lengths follow from where the devices were proposed and
where the walls were traced. The lengths are for checking a rule (is any run
over 90 m?), not a BOQ: a BOQ takes its quantities from a routed design.

How it works, per level:

* The level is rasterised: rooms are passable, a doorway is passable, an
  interior wall costs a penetration (it is crossed only when going round costs
  more), an exterior wall is never crossed. Corridors are cheaper than rooms,
  so routes gather in corridors as containment usually does.
* Head-ends: a telecom room per floor (SC-09), chosen from rooms named server,
  plant or store and stacked over the ground-floor one so the backbone rises
  straight; the fire panel beside the main entrance; the access controller in
  the ground-floor telecom room. Floors above reach the panel and controller
  through the riser.
* Data outlets and access devices are home runs to their head-end. Fire alarm
  devices share a loop per floor that follows the containment out and back.
* Clashes: two services sharing the same path at the same height, a wall
  device inside a door or window opening, two devices on top of each other.
  Shared paths are resolved by giving each service its own lane and tier in
  the ceiling void; the others are moved.
* Review: every rule below is checked, corrections are applied where the rule
  says what to do (add a detector, a call point, a telecom room), and the
  review runs again. What it cannot fix is reported, not hidden.
"""
from __future__ import annotations

import heapq
import math

import numpy as np
from PIL import Image, ImageDraw

from .devices import _beside_door, _cover, _device, _inside, _room_at

CORRIDOR_LIKE = {"corridor", "reception", "open_office"}
NO_EQUIPMENT = {"toilet", "stair", "lift", "corridor", "kitchen", "reception"}
TR_PREFERENCE = ["server", "plant", "store"]
WALL_FACTOR = 20.0           # crossing 1 m of interior wall costs as much as 20 m of corridor
ROOM_FACTOR = 1.5            # a room costs half again a corridor
LANE_M = 0.15                # lane spacing used to draw the services apart
CLEARANCE_M = 0.05           # two services closer than this count as a clash
DEVICE_SPACING_M = 0.15      # centre-to-centre; closer and two wall devices overlap
SYSTEM_ORDER = ["fire_alarm", "data", "access_control"]


# -- the level as a grid ---------------------------------------------------------------

class Grid:
    def __init__(self, level: dict, rooms: list[dict]):
        xs = [p[0] for f in level["footprint"] for p in f["outer"]]
        ys = [p[1] for f in level["footprint"] for p in f["outer"]]
        area = (max(xs) - min(xs)) * (max(ys) - min(ys))
        self.g = g = max(0.2, math.sqrt(area / 60000.0))
        self.x0, self.y1 = min(xs) - 2 * g, max(ys) + 2 * g
        self.W = int((max(xs) - self.x0) / g) + 3
        self.H = int((self.y1 - min(ys)) / g) + 3
        self.rooms = rooms

        def px(poly):
            return [((x - self.x0) / g, (self.y1 - y) / g) for x, y in poly]

        inside = Image.new("L", (self.W, self.H), 0)
        d = ImageDraw.Draw(inside)
        for f in level["footprint"]:
            d.polygon(px(f["outer"]), fill=1)
            for h in f.get("holes", []):
                d.polygon(px(h), fill=0)
        room_img = Image.new("I", (self.W, self.H), 0)
        d = ImageDraw.Draw(room_img)
        for i, r in enumerate(rooms):
            d.polygon(px(r["footprint_m"]), fill=i + 1)
        door_img = Image.new("L", (self.W, self.H), 0)
        d = ImageDraw.Draw(door_img)
        for op in level["openings"]:
            if op["kind"] not in ("door", "opening"):
                continue
            a = math.radians(op["angle_deg"])
            ux, uy, nx, ny = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
            hw, hd = op["width_m"] / 2 - 0.05, op["thickness_m"] / 2 + g
            cx, cy = op["center"]
            d.polygon(px([(cx + sx * ux * hw + sy * nx * hd, cy + sx * uy * hw + sy * ny * hd)
                          for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]), fill=1)

        self.inside = np.array(inside, bool)
        self.room = np.array(room_img, np.int32)
        self.door = np.array(door_img, bool) & self.inside
        outside = ~self.inside
        near_out = outside.copy()
        for _ in range(2):          # an exterior wall: within two cells of outdoors
            n = near_out.copy()
            n[1:] |= near_out[:-1]
            n[:-1] |= near_out[1:]
            n[:, 1:] |= near_out[:, :-1]
            n[:, :-1] |= near_out[:, 1:]
            near_out = n
        self.wall = self.inside & (self.room == 0) & ~self.door
        cost = np.full((self.H, self.W), np.inf)
        types = np.array(["" ] + [r.get("type") or "" for r in rooms], object)
        in_room = self.room > 0
        corridor = np.vectorize(lambda t: t in CORRIDOR_LIKE)(types)[self.room] & in_room
        cost[in_room] = ROOM_FACTOR
        cost[corridor] = 1.0
        cost[self.door] = 1.0
        interior_wall = self.wall & ~near_out
        cost[interior_wall] = WALL_FACTOR
        self.cost = cost.ravel()
        self.wall_flat = self.wall.ravel()

    def cell(self, x, y):
        c = int((x - self.x0) / self.g)
        r = int((self.y1 - y) / self.g)
        return min(max(r, 0), self.H - 1), min(max(c, 0), self.W - 1)

    def xy(self, idx):
        r, c = divmod(idx, self.W)
        return self.x0 + (c + 0.5) * self.g, self.y1 - (r + 0.5) * self.g

    def nearest_open(self, x, y, reach=8):
        """The passable cell nearest a point: wall devices sit in the wall's face."""
        r0, c0 = self.cell(x, y)
        best, bd = None, math.inf
        for r in range(max(0, r0 - reach), min(self.H, r0 + reach + 1)):
            for c in range(max(0, c0 - reach), min(self.W, c0 + reach + 1)):
                i = r * self.W + c
                if self.cost[i] <= ROOM_FACTOR:
                    dd = (r - r0) ** 2 + (c - c0) ** 2
                    if dd < bd:
                        best, bd = i, dd
        return best

    def dijkstra(self, src):
        n = self.W * self.H
        dist = np.full(n, np.inf)
        parent = np.full(n, -1, np.int64)
        dist[src] = 0.0
        heap = [(0.0, src)]
        W, g, cost = self.W, self.g, self.cost
        # Square to the grid only: containment runs along and across a building,
        # not diagonally over rooms, and its length is measured the same way.
        steps = [(-1, 0, 1.0), (1, 0, 1.0), (0, -1, 1.0), (0, 1, 1.0)]
        while heap:
            d0, i = heapq.heappop(heap)
            if d0 > dist[i]:
                continue
            r, c = divmod(i, W)
            for dr, dc, s in steps:
                rr, cc = r + dr, c + dc
                if rr < 0 or cc < 0 or rr >= self.H or cc >= W:
                    continue
                j = rr * W + cc
                cj = cost[j]
                if cj == math.inf:
                    continue
                nd = d0 + s * g * (cost[i] + cj) / 2
                if nd < dist[j]:
                    dist[j] = nd
                    parent[j] = i
                    heapq.heappush(heap, (nd, j))
        return dist, parent

    def path(self, parent, i):
        out = []
        while i != -1:
            out.append(int(i))
            i = parent[i]
        return out[::-1]

    def length(self, cells):
        g = self.g
        total = 0.0
        for a, b in zip(cells, cells[1:]):
            ra, ca = divmod(a, self.W)
            rb, cb = divmod(b, self.W)
            total += g * math.hypot(ra - rb, ca - cb)
        return total

    def penetrations(self, cells):
        n, was = 0, False
        for i in cells:
            w = bool(self.wall_flat[i])
            if w and not was:
                n += 1
            was = w
        return n

    def polyline(self, cells, z):
        pts = [self.xy(i) for i in cells]
        if len(pts) > 2:
            keep = [pts[0]]
            for k in range(1, len(pts) - 1):
                (ax, ay), (bx, by), (cx, cy) = keep[-1], pts[k], pts[k + 1]
                # Keep a corner, and a turn-back: a loop goes out along a branch and returns.
                straight = abs((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) <= 1e-6
                onward = (bx - ax) * (cx - bx) + (by - ay) * (cy - by) > 0
                if not (straight and onward):
                    keep.append(pts[k])
            keep.append(pts[-1])
            pts = keep
        return [[round(x, 3), round(y, 3), round(z, 3)] for x, y in pts]


# -- helpers -----------------------------------------------------------------------------

def _centroid(poly):
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    if _inside(cx, cy, poly):
        return cx, cy
    return poly[0][0] * 0.9 + cx * 0.1, poly[0][1] * 0.9 + cy * 0.1


def _equipment(n, kind, system, room, x, y, z, rule, basis):
    d = _device(n, kind, system, room, x, y, z, rule, basis)
    d["id"] = f"equipment-{n}"
    d["name"] = f"Proposed {kind.replace('_', ' ')} ({room['label']})"
    d["equipment"] = True
    return d


def _tr_candidates(rooms):
    pool = [r for r in rooms if r.get("type") not in NO_EQUIPMENT and r.get("area_m2", 0) >= 4]
    for t in TR_PREFERENCE:
        hit = [r for r in pool if r.get("type") == t]
        if hit:
            return hit, f"a room named as {t}"
    return pool, "no room is named as a server, plant or store room, so the room giving the shortest longest run"


def _pick_tr(rooms, targets, exclude=()):
    pool, why = _tr_candidates([r for r in rooms if r["id"] not in exclude])
    if not pool:
        return None, why
    if not targets:
        return pool[0], why

    def worst(r):
        cx, cy = _centroid(r["footprint_m"])
        return max(abs(cx - x) + abs(cy - y) for x, y in targets)
    return min(pool, key=worst), why


def _exits(level, rooms, stairs_too=False):
    """Outside doors; with stairs_too, doors into a stair as well (exits, as
    the call-point rule reads them)."""
    stairs = {r["id"] for r in rooms if r.get("type") == "stair"}
    out = []
    for op in level["openings"]:
        if op["kind"] not in ("door", "opening"):
            continue
        if op["exterior"]:
            out.append(op)
        elif stairs_too:
            a = math.radians(op["angle_deg"])
            px, py = -math.sin(a), math.cos(a)
            cx, cy = op["center"]
            near = [_room_at(cx + px * s * 0.5, cy + py * s * 0.5, rooms) for s in (1, -1)]
            if any(r and r["id"] in stairs for r in near):
                out.append(op)
    return out


def _wall_device(d, level_ceiling):
    return d["z_m"] < level_ceiling - 0.05


# -- the checks ----------------------------------------------------------------------------

def _check(code, title, status, detail, items=None, rule=None):
    return {"code": code, "title": title, "status": status, "detail": detail,
            "rule": rule or code, "items": items or []}


def _item(d, note):
    return {"ref": d["id"], "storey": d["storey"], "at": [d["x_m"], d["y_m"], d["z_m"]], "note": note}


def _device_checks(levels, spaces, devices, rules):
    checks = []
    smoke = rules.get("smoke")
    if smoke:
        gaps = []
        for r in spaces:
            if r.get("area_m2", 0) < 1.0 or not r.get("footprint_m"):
                continue
            pts = [(d["x_m"], d["y_m"]) for d in devices
                   if d["device_type"] == "smoke_detector" and d["storey"] == r["storey"]
                   and _inside(d["x_m"], d["y_m"], r["footprint_m"])]
            missing = _cover(r, pts, smoke["radius_m"])
            for x, y in missing:
                gaps.append({"ref": r["id"], "storey": r["storey"], "at": [round(x, 3), round(y, 3), r["base_z_m"] + r["height_m"]],
                             "note": f"{r['label']}: a point beyond {smoke['radius_m']} m of every detector", "room": r["id"]})
        checks.append(_check("SPT-FA-02", "Every point within a detector's coverage radius",
                             "fail" if gaps else "pass",
                             f"{len(gaps)} uncovered area(s)" if gaps else "every room point is reached",
                             gaps))
    cp = rules.get("call_point")
    if cp:
        miss = []
        for lv in levels:
            rooms = [s for s in spaces if s["storey"] == lv["name"]]
            for op in _exits(lv, [s for s in rooms if s.get("footprint_m")], stairs_too=True):
                cx, cy = op["center"]
                near = [d for d in devices if d["device_type"] == "manual_call_point" and d["storey"] == lv["name"]
                        and math.hypot(d["x_m"] - cx, d["y_m"] - cy) <= cp["max_from_exit_m"] + op["width_m"] / 2]
                if not near:
                    miss.append({"ref": f"door@{cx:.1f},{cy:.1f}", "storey": lv["name"], "at": [cx, cy, lv["elevation_m"] + 1.2],
                                 "note": f"exit door with no call point within {cp['max_from_exit_m']} m", "op": op})
        checks.append(_check("SPT-FA-11", "A call point at every exit door", "fail" if miss else "pass",
                             f"{len(miss)} exit door(s) without one" if miss else "every exit door has one", miss))
    acc = rules.get("access")
    if acc:
        miss = []
        for rd in [d for d in devices if d["device_type"] == "card_reader"]:
            have = {d["device_type"] for d in devices if d["storey"] == rd["storey"]
                    and math.hypot(d["x_m"] - rd["x_m"], d["y_m"] - rd["y_m"]) < 1.6}
            lack = {"exit_button", "door_contact"} - have
            if lack:
                miss.append(_item(rd, "controlled door without " + " and ".join(sorted(lack)).replace("_", " ")))
        checks.append(_check("SPT-AC-08", "Door contact and exit button on every controlled door",
                             "fail" if miss else "pass",
                             f"{len(miss)} door(s) incomplete" if miss else "every controlled door is complete", miss,
                             rule="SPT-AC-08 (practice)"))
    # Device clashes: a wall device inside an opening, or two devices on top of each other.
    clashes = []
    for lv in levels:
        ceiling = lv["elevation_m"] + lv["ceiling_height_m"]
        on = [d for d in devices if d["storey"] == lv["name"]]
        for d in on:
            # A door contact is mounted on the door head by design.
            if not _wall_device(d, ceiling) or d["device_type"] == "door_contact":
                continue
            for op in lv["openings"]:
                a = math.radians(op["angle_deg"])
                ux, uy = math.cos(a), math.sin(a)
                dx, dy = d["x_m"] - op["center"][0], d["y_m"] - op["center"][1]
                along, across = dx * ux + dy * uy, -dx * uy + dy * ux
                z = d["z_m"] - lv["elevation_m"]
                if abs(along) < op["width_m"] / 2 - 0.02 and abs(across) < op["thickness_m"] / 2 + 0.12 \
                        and op["sill_m"] <= z < op["head_m"]:
                    clashes.append({**_item(d, f"inside a {op['kind']} opening"), "kind": "opening", "op": op})
        for i, a in enumerate(on):
            for b in on[i + 1:]:
                if a.get("equipment") or b.get("equipment"):
                    continue
                if math.dist((a["x_m"], a["y_m"], a["z_m"]), (b["x_m"], b["y_m"], b["z_m"])) < DEVICE_SPACING_M:
                    clashes.append({**_item(b, f"overlaps {a['name']}"), "kind": "overlap", "other": a["id"]})
    checks.append(_check("DEVICE-CLASH", "No device in an opening or on top of another",
                         "fail" if clashes else "pass",
                         f"{len(clashes)} clash(es)" if clashes else "no device clashes", clashes,
                         rule="geometry"))
    # Every room reachable from outside, through doors and stairs.
    by_id = {s["id"]: s for s in spaces}
    adj = {s["id"]: set() for s in spaces}
    start = set()
    for lv in levels:
        rooms = [s for s in spaces if s["storey"] == lv["name"] and s.get("footprint_m")]
        for op in lv["openings"]:
            if op["kind"] not in ("door", "opening"):
                continue
            a = math.radians(op["angle_deg"])
            px, py = -math.sin(a), math.cos(a)
            cx, cy = op["center"]
            off = op["thickness_m"] / 2 + 0.3
            sides = [_room_at(cx + px * s * off, cy + py * s * off, rooms) for s in (1, -1)]
            ids = [r["id"] for r in sides if r]
            if op["exterior"]:
                start.update(ids)
            if len(ids) == 2:
                adj[ids[0]].add(ids[1])
                adj[ids[1]].add(ids[0])
    stairs = [s for s in spaces if s.get("type") == "stair" and s.get("footprint_m")]
    for a in stairs:
        for b in stairs:
            if a["storey"] != b["storey"] and _inside(*_centroid(b["footprint_m"]), a["footprint_m"]):
                adj[a["id"]].add(b["id"])
    seen, todo = set(start), list(start)
    while todo:
        for nb in adj[todo.pop()]:
            if nb not in seen:
                seen.add(nb)
                todo.append(nb)
    unreached = [s for s in spaces if s["id"] not in seen and s.get("area_m2", 0) >= 2 and s.get("type") not in ("lift",)]
    items = [{"ref": s["id"], "storey": s["storey"],
              "at": [*_centroid(s["footprint_m"]), s["base_z_m"] + 1.0],
              "note": f"{s['label']}: no route in from an outside door"} for s in unreached]
    if not start:
        checks.append(_check("ROOM-ACCESS", "Every room reachable from an outside door", "not_checked",
                             "no outside door was found: the entrance may have been read as a window or an "
                             "opening (no swing or door block drawn)", [], rule="plan reading"))
    else:
        checks.append(_check("ROOM-ACCESS", "Every room reachable from an outside door",
                             "fail" if items else "pass",
                             f"{len(items)} room(s) with no door route in" if items else "every room has a door route in",
                             items, rule="plan reading"))
    return checks


# -- routing ---------------------------------------------------------------------------------

class Router:
    def __init__(self, levels, spaces, devices, rules, notes):
        self.levels, self.spaces, self.devices, self.rules, self.notes = levels, spaces, devices, rules, notes
        self.grids = {}
        self.equipment = []
        self.trs = {}            # storey -> [equipment]
        self.extra_trs = []
        for lv in levels:
            rooms = [s for s in spaces if s["storey"] == lv["name"] and s.get("footprint_m")]
            if rooms:
                self.grids[lv["name"]] = Grid(lv, rooms)

    def void_z(self, lv):
        """Containment height: halfway up the void between ceiling and slab."""
        ceiling = lv["elevation_m"] + lv["ceiling_height_m"]
        slab_under = lv["elevation_m"] + lv["wall_height_m"]
        return ceiling + max(slab_under - ceiling, 0.1) / 2

    def place_heads(self):
        n = [0]

        def add(kind, system, room, x, y, z, rule, basis):
            n[0] += 1
            e = _equipment(n[0], kind, system, room, x, y, z, rule, basis)
            self.equipment.append(e)
            return e

        ground = self.levels[0]
        g_rooms = [s for s in self.spaces if s["storey"] == ground["name"] and s.get("footprint_m")]
        outlets = lambda name: [(d["x_m"], d["y_m"]) for d in self.devices  # noqa: E731
                                if d["storey"] == name and d["system"] == "data"]
        tr0, why = _pick_tr(g_rooms, outlets(ground["name"]))
        sc09 = self.rules["telecom_room"]
        if tr0 is None:
            self.notes.append("No room on the ground floor can take a telecom room; nothing is routed.")
            return False
        x, y = _centroid(tr0["footprint_m"])
        self.riser = (x, y)
        self.trs[ground["name"]] = [add("telecom_rack", "data", tr0, x, y, tr0["base_z_m"],
                                        sc09["rule"], f"telecom room on {ground['name']}: {why} ({sc09['source']})")]
        self.acs = add("access_controller", "access_control", tr0, x + 0.6, y, tr0["base_z_m"] + 1.5,
                       "practice", "door controller in the ground-floor telecom room; its position is a "
                               "security design decision")
        for lv in self.levels[1:]:
            rooms = [s for s in self.spaces if s["storey"] == lv["name"] and s.get("footprint_m")]
            if not rooms:
                continue
            over = _room_at(x, y, rooms)
            if over and over.get("type") in TR_PREFERENCE:
                room, why_l, px, py = over, "stacked over the ground-floor telecom room, so the backbone rises straight", x, y
            else:
                room, why_l = _pick_tr(rooms, outlets(lv["name"]))
                if room is None:
                    continue
                px, py = _centroid(room["footprint_m"])
            self.trs[lv["name"]] = [add("telecom_rack", "data", room, px, py, room["base_z_m"], sc09["rule"],
                                        f"telecom room on {lv['name']}: {why_l} ({sc09['source']})")]
        # The fire panel beside the main entrance, inside.
        exits = _exits(ground, g_rooms)
        main = None
        for op in exits:
            def pick(sides):
                ok = [s for s in sides if s[1] is not None]
                return ok[0] if ok else None
            spot = _beside_door(op, g_rooms, 0.8, pick)
            if spot and (main is None or spot[0].get("type") in ("reception", "corridor")):
                main = spot
                if spot[0].get("type") in ("reception", "corridor"):
                    break
        if main:
            room, fx, fy, _yaw = main
        else:
            room, (fx, fy) = tr0, (x - 0.6, y)
        self.facp = add("fire_alarm_panel", "fire_alarm", room, fx, fy, room["base_z_m"] + 1.5, "practice",
                        "beside the main entrance, where the fire service arrives. The panel location is agreed "
                        "with the authority (Civil Defense); the rules library does not fix it")
        return True

    def _root(self, lv, head):
        """The cell a level's runs start from, and the run from the head-end to it."""
        grid = self.grids[lv["name"]]
        if head["storey"] == lv["name"]:
            return grid.nearest_open(head["x_m"], head["y_m"]), 0.0, None
        # Through the riser: along the ground floor to it, then up.
        g0 = self.grids[head["storey"]]
        src = g0.nearest_open(head["x_m"], head["y_m"])
        dist, parent = self._tree(head["storey"], src)
        rc = g0.nearest_open(*self.riser)
        horiz = float(dist[rc]) if rc is not None and np.isfinite(dist[rc]) else 0.0
        vertical = lv["elevation_m"] - self.levels[0]["elevation_m"]
        return grid.nearest_open(*self.riser), horiz + vertical, (head["storey"], src, rc)

    _trees: dict = {}

    def _tree(self, storey, src):
        key = (storey, src)
        if key not in self._trees:
            self._trees[key] = self.grids[storey].dijkstra(src)
        return self._trees[key]

    def route(self, tiers=False):
        self._trees = {}
        routes, rid = [], [0]
        slack = self.rules["slack"]

        def new(system, kind, storey, pts, length, extra, pen, ends, note=""):
            rid[0] += 1
            routes.append({"id": f"route-{rid[0]}", "system": system, "kind": kind, "storey": storey,
                           "points": pts, "length_m": round(length, 2), "via_riser_m": round(extra, 2),
                           "penetrations": pen, "ends": ends, "note": note})
            return routes[-1]

        for lv in self.levels:
            name = lv["name"]
            if name not in self.grids:
                continue
            grid = self.grids[name]
            zv = self.void_z(lv)
            mine = [d for d in self.devices if d["storey"] == name and not d.get("equipment")]
            # Data: home runs to the nearest telecom room on the floor.
            trs = self.trs.get(name, [])
            data = [d for d in mine if d["system"] == "data"]
            if trs and data:
                trees = []
                for tr in trs:
                    src = grid.nearest_open(tr["x_m"], tr["y_m"])
                    trees.append((tr, src, *self._tree(name, src)))
                for d in data:
                    c = grid.nearest_open(d["x_m"], d["y_m"])
                    if c is None:
                        continue
                    tr, src, dist, parent = min(trees, key=lambda t: t[2][c])
                    if not np.isfinite(dist[c]):
                        continue
                    cells = grid.path(parent, c)
                    horiz = grid.length(cells)
                    drop = (zv - d["z_m"]) + (zv - tr["z_m"])
                    pts = [[tr["x_m"], tr["y_m"], tr["z_m"]], [tr["x_m"], tr["y_m"], zv]] + grid.polyline(cells, zv) \
                        + [[d["x_m"], d["y_m"], zv], [d["x_m"], d["y_m"], d["z_m"]]]
                    total = horiz + drop + slack["tr_m"] + slack["outlet_m"]
                    r = new("data", "home_run", name, pts, total, 0.0, grid.penetrations(cells),
                            [tr["id"], d["id"]], f"includes {slack['tr_m']} m + {slack['outlet_m']} m slack ({slack['rule']})")
                    r["permanent_link_m"] = round(total, 2)
            # Access: home runs to the controller.
            acc = [d for d in mine if d["system"] == "access_control"]
            if acc and getattr(self, "acs", None):
                root, extra, _ = self._root(lv, self.acs)
                if root is not None:
                    dist, parent = self._tree(name, root)
                    for d in acc:
                        c = grid.nearest_open(d["x_m"], d["y_m"])
                        if c is None or not np.isfinite(dist[c]):
                            continue
                        cells = grid.path(parent, c)
                        horiz = grid.length(cells)
                        start = [self.acs["x_m"], self.acs["y_m"], self.acs["z_m"]] if not extra else \
                            [*grid.xy(root), lv["elevation_m"]]
                        pts = [start, [start[0], start[1], zv]] + grid.polyline(cells, zv) \
                            + [[d["x_m"], d["y_m"], zv], [d["x_m"], d["y_m"], d["z_m"]]]
                        new("access_control", "home_run", name, pts, horiz + extra + (zv - d["z_m"]) * 2, extra,
                            grid.penetrations(cells), [self.acs["id"], d["id"]],
                            "from the controller through the riser" if extra else "")
            # Fire alarm: one loop per floor, out along the containment and back.
            fire = [d for d in mine if d["system"] == "fire_alarm"]
            if fire and getattr(self, "facp", None):
                root, extra, _ = self._root(lv, self.facp)
                if root is None:
                    continue
                dist, parent = self._tree(name, root)
                at = {}
                for d in fire:
                    c = grid.nearest_open(d["x_m"], d["y_m"])
                    if c is not None and np.isfinite(dist[c]):
                        at.setdefault(c, []).append(d)
                if not at:
                    continue
                children: dict[int, list[int]] = {}
                for c in at:
                    i = c
                    while parent[i] != -1:
                        p = int(parent[i])
                        kids = children.setdefault(p, [])
                        if i in kids:
                            break
                        kids.append(i)
                        i = p
                # Depth-first walk of the containment tree: the loop cable goes out
                # along each branch and comes back along it.
                order, walk = list(at.get(root, [])), [root]
                stack = [(root, iter(children.get(root, [])))]
                while stack:
                    nxt = next(stack[-1][1], None)
                    if nxt is None:
                        stack.pop()
                        if stack:
                            walk.append(stack[-1][0])
                        continue
                    walk.append(nxt)
                    order.extend(at.get(nxt, []))
                    stack.append((nxt, iter(children.get(nxt, []))))
                horiz = grid.length(walk)
                drops = sum(2 * max(zv - d["z_m"], 0) for d in fire)
                pts = grid.polyline(walk, zv)
                if extra:
                    pts = [[pts[0][0], pts[0][1], lv["elevation_m"]]] + pts + [[pts[-1][0], pts[-1][1], lv["elevation_m"]]]
                else:
                    f = [self.facp["x_m"], self.facp["y_m"], self.facp["z_m"]]
                    pts = [f, [f[0], f[1], zv]] + pts + [[f[0], f[1], zv], f]
                spurs = [[[d["x_m"], d["y_m"], zv], [d["x_m"], d["y_m"], d["z_m"]]] for d in fire
                         if zv - d["z_m"] > 0.3]
                r = new("fire_alarm", "loop", name, pts, horiz + drops + 2 * extra, extra,
                        grid.penetrations(walk), [self.facp["id"]] + [d["id"] for d in order],
                        f"{len(order)} devices on one loop, out and back along the containment")
                r["spurs"] = spurs
                r["devices"] = len(order)
        # Backbone: each floor's telecom room up the riser to the ground floor's.
        if len(self.trs) > 1:
            base = self.trs[self.levels[0]["name"]][0]
            for lv in self.levels[1:]:
                for tr in self.trs.get(lv["name"], []):
                    zv = self.void_z(lv)
                    new("data", "backbone", lv["name"],
                        [[base["x_m"], base["y_m"], base["z_m"]], [self.riser[0], self.riser[1], zv],
                         [tr["x_m"], self.riser[1], zv], [tr["x_m"], tr["y_m"], zv],
                         [tr["x_m"], tr["y_m"], tr["z_m"]]],
                        abs(zv - base["z_m"]) + abs(self.riser[0] - tr["x_m"]) + abs(self.riser[1] - tr["y_m"]), 0.0, 0,
                        [base["id"], tr["id"]], "backbone (fibre); SC-01's 90 m applies to horizontal links only")
        return routes


def _offset(pts, d):
    """The polyline moved sideways by d: each run parallel to its original, the
    corners mitred, and a turn-back capped across the end of the branch."""
    pts = [list(p) for p in pts]
    if abs(d) < 1e-9 or len(pts) < 2:
        return pts
    segs = []
    for a, b in zip(pts, pts[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        segs.append((-dy / L, dx / L) if L > 1e-9 else None)
    # A zero-length piece takes its neighbour's direction.
    for i in range(len(segs)):
        if segs[i] is None:
            segs[i] = next((x for x in segs[i:] + segs[:i][::-1] if x), (0.0, 0.0))

    def at(p, n):
        return [round(p[0] + n[0] * d, 3), round(p[1] + n[1] * d, 3), p[2]]
    out = [at(pts[0], segs[0])]
    for k in range(1, len(pts) - 1):
        n1, n2 = segs[k - 1], segs[k]
        dot = n1[0] * n2[0] + n1[1] * n2[1]
        if dot < -0.5:                      # a turn-back: across the branch end
            out.append(at(pts[k], n1))
            out.append(at(pts[k], n2))
        else:
            m = ((n1[0] + n2[0]) / (1 + dot), (n1[1] + n2[1]) / (1 + dot))
            out.append(at(pts[k], m))
    out.append(at(pts[-1], segs[-1]))
    return out


def _segments(routes):
    for r in routes:
        if r["kind"] == "backbone":
            continue
        pts = r["points"][1:-1] if len(r["points"]) > 3 else r["points"]
        for a, b in zip(pts, pts[1:]):
            if a[2] == b[2]:
                yield r, a, b


def _route_clashes(routes):
    """Pairs of different services closer than the clearance, counted once per
    pair of segments. Runs of the same service share their containment."""
    segs = list(_segments(routes))
    buckets: dict[tuple, list[int]] = {}
    for k, (r, a, b) in enumerate(segs):
        for gx in range(int(min(a[0], b[0])), int(max(a[0], b[0])) + 1):
            for gy in range(int(min(a[1], b[1])), int(max(a[1], b[1])) + 1):
                buckets.setdefault((r["storey"], gx, gy), []).append(k)
    found, seen, places = [], set(), set()

    def dist_seg(p1, p2, q1, q2):
        def pt_seg(p, a, b):
            ab = [b[i] - a[i] for i in range(3)]
            L2 = sum(x * x for x in ab) or 1e-12
            t = max(0.0, min(1.0, sum((p[i] - a[i]) * ab[i] for i in range(3)) / L2))
            return math.dist(p, [a[i] + ab[i] * t for i in range(3)])
        # Closest approach of two straight runs, sampled finely enough for clearance checks.
        best = min(pt_seg(p1, q1, q2), pt_seg(p2, q1, q2), pt_seg(q1, p1, p2), pt_seg(q2, p1, p2))
        n = max(2, int(math.dist(p1, p2) / 0.1))
        for i in range(n + 1):
            t = i / n
            best = min(best, pt_seg([p1[j] + (p2[j] - p1[j]) * t for j in range(3)], q1, q2))
        return best

    for idx in buckets.values():
        for i in range(len(idx)):
            for j in range(i + 1, len(idx)):
                a, b = idx[i], idx[j]
                if (a, b) in seen:
                    continue
                seen.add((a, b))
                ra, a1, a2 = segs[a]
                rb, b1, b2 = segs[b]
                if ra["system"] == rb["system"]:
                    continue
                if dist_seg(a1, a2, b1, b2) < CLEARANCE_M:
                    mid = [round((a1[k] + a2[k] + b1[k] + b2[k]) / 4, 3) for k in range(3)]
                    place = (ra["storey"], *sorted((ra["system"], rb["system"])), round(mid[0]), round(mid[1]))
                    if place in places:
                        continue
                    places.add(place)
                    found.append({"ref": f"{ra['id']}×{rb['id']}", "storey": ra["storey"], "at": mid,
                                  "note": f"{ra['system'].replace('_', ' ')} and {rb['system'].replace('_', ' ')} "
                                          "on the same path at the same height"})
    return found


def _coordinate(routes, levels):
    """Give each service its own lane across the containment and its own tier in
    the void, so parallel runs sit side by side and crossings pass over each other."""
    by_name = {lv["name"]: lv for lv in levels}
    systems = [s for s in SYSTEM_ORDER if any(r["system"] == s for r in routes)]
    for r in routes:
        if r["kind"] == "backbone" or r["system"] not in systems:
            continue
        k = systems.index(r["system"])
        lane = (k - (len(systems) - 1) / 2) * LANE_M
        lv = by_name[r["storey"]]
        void = max(lv["wall_height_m"] - lv["ceiling_height_m"], 0.1)
        tier = (k - (len(systems) - 1) / 2) * min(0.08, void / (len(systems) + 1))
        inner = r["points"][1:-1]
        moved = _offset(inner, lane)
        for p in moved:
            p[2] = round(p[2] + tier, 3)
        # Short jogs back over the head-end and the device, so the drops stay vertical.
        ends = [[q[0], q[1], round(q[2] + tier, 3)] for q in (inner[0], inner[-1])]
        r["points"] = [r["points"][0], ends[0]] + moved + [ends[1], r["points"][-1]]
        r["lane"] = {"offset_m": round(lane, 3), "tier_m": round(tier, 3)}
        if r.get("spurs"):
            for s in r["spurs"]:
                s[0][2] = round(s[0][2] + tier, 3)


# -- review and correct --------------------------------------------------------------------

def plan_services(levels, spaces, devices, rules) -> dict:
    """Head-ends, routes, clashes and a two-pass review. Returns the services
    block for the scene, and mutates `devices` with the corrections it makes."""
    notes: list[str] = []
    R = rules.get("routing") or {}
    corrections = []
    n_next = [max([int(d["id"].split("-")[-1]) for d in devices] or [0])]

    def add_device(kind, system, room, x, y, z, rule, basis, yaw=0.0):
        n_next[0] += 1
        d = _device(n_next[0], kind, system, room, x, y, z, rule, basis, yaw)
        d["correction"] = True
        devices.append(d)
        return d

    first = _device_checks(levels, spaces, devices, rules)

    # -- corrections the rules say how to make
    for chk in first:
        if chk["status"] != "fail":
            continue
        if chk["code"] == "SPT-FA-02":
            sm = rules["smoke"]
            for it in chk["items"]:
                room = next(s for s in spaces if s["id"] == it["room"])
                d = add_device("smoke_detector", "fire_alarm", room, it["at"][0], it["at"][1],
                               room["base_z_m"] + room["height_m"], sm["rule"],
                               f"added by the review: a point was beyond the {sm['radius_m']} m radius")
                corrections.append({"check": chk["code"], "ref": d["id"], "what": f"added a smoke detector in {room['label']}"})
        elif chk["code"] == "SPT-FA-11":
            cp = rules["call_point"]
            for it in chk["items"]:
                op = it["op"]
                rooms = [s for s in spaces if s["storey"] == it["storey"]]
                spot = _beside_door(op, rooms, min(0.3, cp["max_from_exit_m"] / 2),
                                    lambda sides: next((s for s in sides if s[1]), None))
                if spot:
                    room, x, y, yaw = spot
                    d = add_device("manual_call_point", "fire_alarm", room, x, y, room["base_z_m"] + cp["height_m"],
                                   cp["rule"], f"added by the review beside an exit door ({cp['source']})", yaw)
                    corrections.append({"check": chk["code"], "ref": d["id"], "what": f"added a call point in {room['label']}"})
        elif chk["code"] == "DEVICE-CLASH":
            for it in chk["items"]:
                d = next(x for x in devices if x["id"] == it["ref"])
                yaw = math.radians(d.get("yaw_deg") or 0.0)
                wx, wy = -math.sin(yaw), math.cos(yaw)     # along the wall the device faces out of
                if it["kind"] == "opening":
                    op = it["op"]
                    a = math.radians(op["angle_deg"])
                    ux, uy = math.cos(a), math.sin(a)
                    dx, dy = d["x_m"] - op["center"][0], d["y_m"] - op["center"][1]
                    along = dx * ux + dy * uy
                    sgn = 1 if along >= 0 else -1
                    shift = op["width_m"] / 2 + 0.15 - abs(along)
                    d["x_m"] = round(d["x_m"] + ux * sgn * shift, 3)
                    d["y_m"] = round(d["y_m"] + uy * sgn * shift, 3)
                    what = f"moved {d['name']} {shift:.2f} m out of a {op['kind']} opening"
                else:
                    o = next(x for x in devices if x["id"] == it["other"])
                    s = 1 if (d["x_m"] - o["x_m"]) * wx + (d["y_m"] - o["y_m"]) * wy >= 0 else -1
                    d["x_m"] = round(d["x_m"] + wx * s * 0.2, 3)
                    d["y_m"] = round(d["y_m"] + wy * s * 0.2, 3)
                    what = f"moved {d['name']} 0.2 m along the wall, clear of {o['name']}"
                d["basis"] = d["basis"] + f"; moved by the review: {what.split(' ', 1)[1]}"
                corrections.append({"check": chk["code"], "ref": d["id"], "what": what})

    if not R:
        second = _device_checks(levels, spaces, devices, rules)
        return {"equipment": [], "routes": [], "totals": [], "clashes": None,
                "review": _review(first, second, corrections, [], [], R, notes), "notes": notes}

    router = Router(levels, spaces, devices, rules | {"telecom_room": R["telecom_room"], "slack": R["slack"]}, notes)
    if not router.place_heads():
        second = _device_checks(levels, spaces, devices, rules)
        return {"equipment": [], "routes": [], "totals": [], "clashes": None,
                "review": _review(first, second, corrections, [], [], R, notes), "notes": notes}
    routes = router.route()
    first_route = _route_checks(levels, spaces, routes, router, R)

    # SC-01 / SC-09: a run over the limit, or a floor over the area, takes another telecom room.
    for _ in range(3):
        long_runs = [r for r in routes if r.get("permanent_link_m", 0) > R["permanent_link"]["max_m"]]
        over_area = {lv["name"] for lv in levels
                     if sum(s.get("area_m2", 0) for s in spaces if s["storey"] == lv["name"])
                     > R["telecom_room"]["area_per_tr_m2"] * len(router.trs.get(lv["name"], []))}
        need = {r["storey"] for r in long_runs} | over_area
        if not need:
            break
        for storey in need:
            rooms = [s for s in spaces if s["storey"] == storey and s.get("footprint_m")]
            far = [(d["x_m"], d["y_m"]) for r in long_runs if r["storey"] == storey
                   for d in devices if d["id"] == r["ends"][1]]
            if not far:
                far = [(d["x_m"], d["y_m"]) for d in devices if d["storey"] == storey and d["system"] == "data"]
            used = {e["space"] for e in router.trs.get(storey, [])}
            room, why = _pick_tr([r for r in rooms if r["label"] not in used], far)
            if room is None:
                notes.append(f"{storey}: another telecom room is needed but no room can take one.")
                continue
            x, y = _centroid(room["footprint_m"])
            n = len(router.equipment) + 1
            e = _equipment(n, "telecom_rack", "data", room, x, y, room["base_z_m"], R["telecom_room"]["rule"],
                           f"added by the review: {'runs over ' + str(R['permanent_link']['max_m']) + ' m' if far else 'floor area'} "
                           f"({R['telecom_room']['source']}); {why}")
            router.equipment.append(e)
            router.trs.setdefault(storey, []).append(e)
            corrections.append({"check": R["telecom_room"]["rule"], "ref": e["id"],
                                "what": f"added a telecom room in {room['label']} on {storey}"})
        routes = router.route()

    initial_clashes = _route_clashes(routes)
    _coordinate(routes, levels)
    remaining = _route_clashes(routes)
    if initial_clashes:
        corrections.append({"check": "ROUTE-CLASH", "ref": None,
                            "what": f"{len(initial_clashes)} service clashes resolved by giving each service its own "
                                    f"lane ({int(LANE_M * 1000)} mm apart) and tier in the ceiling void"})

    second = _device_checks(levels, spaces, devices, rules) + _route_checks(levels, spaces, routes, router, R)
    first = first + first_route
    first.append(_check("ROUTE-CLASH", "Services do not clash", "fail" if initial_clashes else "pass",
                        f"{len(initial_clashes)} place(s) where two services share a path at one height"
                        if initial_clashes else "no clashes", initial_clashes[:200], rule="coordination"))
    second.append(_check("ROUTE-CLASH", "Services do not clash", "fail" if remaining else "pass",
                         f"{len(remaining)} clash(es) remain" if remaining else
                         f"none: {len(initial_clashes)} resolved", remaining[:200], rule="coordination"))

    totals = {}
    for r in routes:
        t = totals.setdefault((r["system"], r["kind"]), {"system": r["system"], "kind": r["kind"],
                                                          "runs": 0, "length_m": 0.0, "penetrations": 0})
        t["runs"] += 1
        t["length_m"] = round(t["length_m"] + r["length_m"], 1)
        t["penetrations"] += r["penetrations"]
    return {
        "equipment": router.equipment, "routes": routes, "totals": list(totals.values()),
        "clashes": {"initial": len(initial_clashes), "remaining": len(remaining),
                    "clearance_m": CLEARANCE_M, "lane_m": LANE_M},
        "review": _review(first, second, corrections, routes, router.equipment, R, notes),
        "riser": [round(router.riser[0], 3), round(router.riser[1], 3)],
        "notes": notes,
    }


def _route_checks(levels, spaces, routes, router, R):
    checks = []
    pl = R["permanent_link"]
    data = [r for r in routes if r["system"] == "data" and r["kind"] == "home_run"]
    over = [r for r in data if r["permanent_link_m"] > pl["max_m"]]
    longest = max((r["permanent_link_m"] for r in data), default=0)
    checks.append(_check(pl["rule"], f"Horizontal link ≤ {pl['max_m']} m",
                         "fail" if over else ("pass" if data else "not_checked"),
                         (f"{len(over)} run(s) over; longest {longest:.1f} m" if over else
                          f"longest {longest:.1f} m, slack included" if data else "no data outlets routed"),
                         [{"ref": r["id"], "storey": r["storey"], "at": r["points"][-1],
                           "note": f"{r['permanent_link_m']:.1f} m"} for r in over]))
    tr = R["telecom_room"]
    short = []
    for lv in levels:
        area = sum(s.get("area_m2", 0) for s in spaces if s["storey"] == lv["name"])
        need = max(1, math.ceil(area / tr["area_per_tr_m2"]))
        have = len(router.trs.get(lv["name"], []))
        if have < need:
            short.append({"ref": lv["name"], "storey": lv["name"], "at": [*router.riser, lv["elevation_m"]],
                          "note": f"{lv['name']}: {have} telecom room(s), {need} needed for {area:.0f} m²"})
    checks.append(_check(tr["rule"], "A telecom room per floor, and per 1,000 m²",
                         "fail" if short else "pass",
                         f"{len(short)} floor(s) short" if short else
                         f"{sum(len(v) for v in router.trs.values())} telecom room(s) for {len(levels)} floor(s)", short))
    rc = R["reader_cable"]
    readers = [r for r in routes if r["system"] == "access_control"]
    far = [r for r in readers if r["length_m"] > rc["wiegand_m"]]
    checks.append(_check(rc["rule"], f"Reader cable ≤ {rc['wiegand_m']} m (Wiegand)",
                         "fail" if far else ("pass" if readers else "not_checked"),
                         (f"{len(far)} run(s) over; use OSDP/RS-485 (≤ {rc['osdp_m']} m) or move the controller"
                          if far else f"longest {max((r['length_m'] for r in readers), default=0):.1f} m"
                          if readers else "no access devices routed"),
                         [{"ref": r["id"], "storey": r["storey"], "at": r["points"][-1],
                           "note": f"{r['length_m']:.1f} m"} for r in far]))
    ll = R["loop_loading"]
    cap = ll.get("loop_capacity")
    loops = [r for r in routes if r["kind"] == "loop"]
    if cap:
        heavy = [r for r in loops if r["devices"] / cap > ll["max_fraction"]]
        checks.append(_check(ll["rule"], f"Loop loading ≤ {int(ll['max_fraction'] * 100)}%",
                             "fail" if heavy else "pass",
                             f"{len(heavy)} loop(s) over" if heavy else
                             f"busiest loop {max((r['devices'] for r in loops), default=0)} of {cap} addresses",
                             [{"ref": r["id"], "storey": r["storey"], "at": r["points"][1] if len(r["points"]) > 1 else r["points"][0],
                               "note": f"{r['devices']} of {cap}"} for r in heavy]))
    else:
        checks.append(_check(ll["rule"], f"Loop loading ≤ {int(ll['max_fraction'] * 100)}%", "not_checked",
                             f"{len(loops)} loop(s), busiest {max((r['devices'] for r in loops), default=0)} devices. "
                             "Not checked: a loop's capacity comes from the chosen panel's datasheet, and none is chosen",
                             []))
    pens = sum(r["penetrations"] for r in routes)
    checks.append(_check("FIRE-STOPPING", "Wall penetrations listed for fire-stopping",
                         "review" if pens else "pass",
                         f"{pens} wall penetration(s); fire-stopping is needed where a wall is fire-rated, "
                         "which a floor plan does not say" if pens else "no wall is crossed outside a doorway",
                         [], rule="practice"))
    return checks


def _review(first, second, corrections, routes, equipment, R, notes):
    def tally(checks):
        return {s: sum(c["status"] == s for c in checks) for s in ("pass", "fail", "review", "not_checked")}

    def clean(checks):
        out = []
        for c in checks:
            c = dict(c)
            c["items"] = [{k: v for k, v in it.items() if k not in ("op",)} for it in c["items"]]
            out.append(c)
        return out
    return {"passes": [{"name": "First review", "checks": clean(first), "tally": tally(first)},
                       {"name": "After corrections", "checks": clean(second), "tally": tally(second)}],
            "corrections": corrections}
