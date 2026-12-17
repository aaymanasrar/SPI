"""Items the drawings do not show, worked out from the devices they do.

Every system needs equipment that is never drawn as a symbol: the fire alarm
panel's loops and isolators, the NVR and its storage, PoE switches, door
controllers, patch panels, racks, cable. This module derives them from the
counted devices, the room layout and the spec, and says how each quantity was
worked out.

Every figure that is not on a drawing or in the spec is a setting with a stated
default (DeriveSettings), and every default that is used is returned as an
Assumption with the document that would settle it. A value the spec states
(storage days, standby hours, spare percentage) replaces the default and is
cited instead. Product-specific values (a panel's loop capacity, a camera's
bitrate) are assumptions until a product is selected.
"""
from __future__ import annotations

import math
from collections import Counter, defaultdict

from pydantic import BaseModel, Field

from ..core import Assumption


class DeriveSettings(BaseModel):
    loop_capacity: int = Field(125, ge=8, le=1000, description="addressable devices one loop takes")
    loop_fill: float = Field(0.8, gt=0, le=1, description="share of loop capacity to use")
    isolator_every: int = Field(20, ge=1, le=64, description="loop devices between isolators")
    fa_drop_m: float = Field(3.0, ge=0, le=20, description="vertical drop per device, metres")
    cable_wastage: float = Field(0.15, ge=0, le=1, description="added to every cable estimate")
    retention_days: int = Field(30, ge=1, le=3650, description="CCTV recording days, unless the spec says")
    camera_bitrate_mbps: float = Field(4.0, gt=0, le=100, description="per camera, recorded stream")
    nvr_spare: float = Field(0.2, ge=0, le=2, description="spare NVR channels")
    switch_ports: int = Field(24, ge=4, le=96, description="PoE ports per access switch")
    switch_spare: float = Field(0.2, ge=0, le=2)
    doors_per_controller: int = Field(2, ge=1, le=64)
    patch_panel_ports: int = Field(24, ge=12, le=96)
    scs_spare: float = Field(0.2, ge=0, le=2, description="spare patch panel ports")
    scs_avg_run_m: float = Field(45.0, gt=0, le=90, description="used when no comms room is found")
    box_m: float = Field(305.0, gt=0, description="metres of cable per box")
    rack_u: int = Field(42, ge=6, le=52)
    speaker_tap_w: float = Field(6.0, gt=0, le=100)
    amplifier_headroom: float = Field(1.25, ge=1, le=3)
    amplifier_sizes_w: list[int] = Field(default_factory=lambda: [120, 240, 360, 480])
    include_general: bool = Field(False, description="add testing, commissioning, as-builts, training")


#: Why each default is what it is, and what would settle it.
BASIS = {
    "loop_capacity": ("typical analogue-addressable loop size", "the selected panel's datasheet"),
    "loop_fill": ("common design practice: leave 20% of each loop free", "the spec's spare-capacity clause"),
    "isolator_every": ("common practice under BS 5839-1 / NFPA 72 Class X: an isolator every ~20 devices",
                       "the spec or the panel maker's loop design rules"),
    "fa_drop_m": ("ceiling-void to device allowance", "the reflected ceiling plan and sections"),
    "cable_wastage": ("10–15% wastage and routing allowance", "the containment layout"),
    "retention_days": ("a common minimum when the spec states none", "the CCTV spec section"),
    "camera_bitrate_mbps": ("about 4 Mbit/s for a 4 MP H.265 stream at 15 fps", "the selected camera and recording settings"),
    "nvr_spare": ("about 20% spare channels", "the spec's spare-capacity clause"),
    "switch_ports": ("a 24-port PoE access switch", "the network design"),
    "switch_spare": ("about 20% spare ports", "the spec's spare-capacity clause"),
    "doors_per_controller": ("a two-door controller", "the selected access control system"),
    "patch_panel_ports": ("24-port patch panels", "the SCS spec"),
    "scs_spare": ("about 20% spare ports", "the SCS spec"),
    "scs_avg_run_m": ("an average horizontal run when the comms room is not on the plan", "the floor's IDF location"),
    "box_m": ("a standard 305 m box", "the cable supplier"),
    "rack_u": ("a 42U floor-standing rack", "the comms room layout"),
    "speaker_tap_w": ("a 6 W tap per ceiling speaker", "the PA design / speaker schedule"),
    "amplifier_headroom": ("20–25% amplifier headroom", "the PA spec"),
}

NVR_SIZES = [8, 16, 32, 64, 128]
FA_LOOP = {"smoke_detector", "heat_detector", "multisensor_detector", "beam_detector", "duct_detector",
           "manual_call_point", "sounder", "strobe", "sounder_strobe"}


def _up(x: float) -> int:
    return int(math.ceil(x - 1e-9))


def _mst_length(points: list[tuple[float, float]]) -> float:
    """Shortest tree joining the points (Prim). A loop is longer than this, which
    is why the wastage allowance is added on top: this is a floor, not a route."""
    if len(points) < 2:
        return 0.0
    inside = {0}
    best = [math.dist(points[0], p) for p in points]
    total = 0.0
    while len(inside) < len(points):
        j = min((i for i in range(len(points)) if i not in inside), key=lambda i: best[i])
        total += best[j]
        inside.add(j)
        for i in range(len(points)):
            if i not in inside:
                best[i] = min(best[i], math.dist(points[j], points[i]))
    return total


def derive(floors: list[dict], counts: Counter, s: DeriveSettings, spec: dict) -> tuple[list[dict], list[Assumption], list[dict]]:
    """(derived lines, assumptions used, clarifications needed).

    floors: [{"name", "multiplier", "drawn": [...devices with x_m, y_m...], "rooms": [...]}]
    counts: (system, device_type) -> total drawn, multipliers applied
    spec: {"retention_days": (value, ref) | None, "standby_hours": (value, ref) | None}
    """
    lines: list[dict] = []
    used: dict[str, Assumption] = {}
    rfi: list[dict] = []

    def assume(key: str, value, unit: str | None = None) -> None:
        basis, verify = BASIS[key]
        used.setdefault(key, Assumption(key=key, value=value, unit=unit, basis=basis, verify_from=verify))

    def add(system, item, desc, unit, qty, basis, assumed=()):
        for k in assumed:
            assume(k, getattr(s, k))
        if qty > 0:
            lines.append({"system": system, "item": item, "description": desc, "unit": unit,
                          "qty": qty, "basis": basis, "source": "derived",
                          "assumed": sorted(assumed)})

    def n(system, *types):
        return sum(counts[(system, t)] for t in types)

    def cable(points_by_floor, drop: float) -> float:
        total = 0.0
        for pts, mult in points_by_floor:
            total += (_mst_length(pts) + drop * len(pts)) * mult
        return total * (1 + s.cable_wastage)

    # ---- fire alarm ---------------------------------------------------------------
    fa = sum(counts[("fire_alarm", t)] for t in FA_LOOP)
    if fa:
        per_loop = max(1, int(s.loop_capacity * s.loop_fill))
        loops = _up(fa / per_loop)
        add("fire_alarm", "fa_panel", f"Addressable fire alarm control panel, {loops} loop(s), with "
            "network/printer interfaces as per spec", "No.", 1,
            f"{fa} loop devices ÷ {per_loop} per loop ({s.loop_capacity} × {s.loop_fill:.0%}) = {loops} loop(s)",
            ("loop_capacity", "loop_fill"))
        n_floors = sum(f["multiplier"] for f in floors if _has(f, "fire_alarm"))
        iso = max(_up(fa / s.isolator_every), n_floors)
        add("fire_alarm", "isolator", "Short-circuit isolator module", "No.", iso,
            f"max({fa} devices ÷ {s.isolator_every} = {_up(fa / s.isolator_every)}, one per floor = {n_floors})",
            ("isolator_every",))
        pts = [([(d["x_m"], d["y_m"]) for d in f["drawn"] if d["system"] == "fire_alarm"
                 and d["device_type"] in FA_LOOP and d["x_m"] is not None], f["multiplier"]) for f in floors]
        m = cable(pts, s.fa_drop_m)
        add("fire_alarm", "fa_cable", "Fire-rated loop cable, 2C × 1.5 mm², as per spec (FR/LSZH)", "m",
            _up(m / 10) * 10,
            f"shortest connection of the loop devices on each floor + {s.fa_drop_m} m drop each, "
            f"× floor multipliers, + {s.cable_wastage:.0%} wastage — an estimate, not a route",
            ("fa_drop_m", "cable_wastage"))
        standby = spec.get("standby_hours")
        add("fire_alarm", "fa_batteries", "Standby battery set for the fire alarm panel"
            + (f", {standby[0]:g} h standby per spec" if standby else ""), "Set", 1,
            "one set per panel; capacity from the standby/alarm calculation"
            + (f" — {standby[0]:g} h standby, spec {standby[1]}" if standby else ""))
        rfi.append({"ref": "Fire alarm", "issue": "Battery capacity needs the selected panel's quiescent and "
                    "alarm currents" + ("" if standby else ", and the spec's standby/alarm durations"),
                    "action": "Run the battery calculation once the panel is selected."})
        rfi.append({"ref": "Fire alarm", "issue": "Monitor and control modules (sprinkler flow/tamper, AHU "
                    "shutdown, lift recall, door release) are not on the ELV drawings",
                    "action": "Get the MEP interface schedule to count them."})

    # ---- PA ----------------------------------------------------------------------
    spk = n("public_address", "speaker")
    if spk:
        watts = spk * s.speaker_tap_w * s.amplifier_headroom
        size = next((w for w in s.amplifier_sizes_w if w >= watts), max(s.amplifier_sizes_w))
        k = _up(watts / size)
        add("public_address", "amplifier", f"PA amplifier, {size} W", "No.", k,
            f"{spk} speakers × {s.speaker_tap_w:g} W × {s.amplifier_headroom} headroom = {watts:.0f} W → "
            f"{k} × {size} W", ("speaker_tap_w", "amplifier_headroom"))

    # ---- CCTV --------------------------------------------------------------------
    cams = n("cctv", "camera", "ptz_camera")
    if cams:
        ch = cams * (1 + s.nvr_spare)
        size = next((x for x in NVR_SIZES if x >= ch), NVR_SIZES[-1])
        k = _up(ch / size)
        add("cctv", "nvr", f"Network video recorder, {size} channels", "No.", k,
            f"{cams} cameras + {s.nvr_spare:.0%} spare = {ch:.0f} channels → {k} × {size}-channel", ("nvr_spare",))
        ret = spec.get("retention_days")
        days = ret[0] if ret else s.retention_days
        if not ret:
            assume("retention_days", s.retention_days, "days")
            rfi.append({"ref": "CCTV", "issue": "No recording period stated in the spec",
                        "action": f"Confirm retention days; storage assumes {s.retention_days} days."})
        tb = cams * s.camera_bitrate_mbps * 86400 * days / 8 / 1e6
        add("cctv", "storage", f"Surveillance-grade storage, {tb:.1f} TB net recording capacity, plus file-system and RAID overhead as per spec", "Lot", 1,
            f"{cams} cameras × {s.camera_bitrate_mbps:g} Mbit/s × {days} days = {tb:.1f} TB net "
            "(before file-system and RAID overhead; calc_engine.video_storage sizes the array)"
            + (f" (days from spec {ret[1]})" if ret else ""), ("camera_bitrate_mbps",))
        ports = _up(cams * (1 + s.switch_spare))
        add("cctv", "poe_switch", f"PoE+ access switch, {s.switch_ports} ports", "No.", _up(ports / s.switch_ports),
            f"{cams} cameras + {s.switch_spare:.0%} spare = {ports} ports ÷ {s.switch_ports}",
            ("switch_ports", "switch_spare"))
        add("cctv", "vms_workstation", "Video management workstation with monitor", "No.", 1,
            "one operator position — size per the spec's control room requirements")

    # ---- access control -------------------------------------------------------------
    readers = n("access_control", "card_reader")
    if readers:
        doors = readers
        add("access_control", "door_controller", "Door controller", "No.", _up(doors / s.doors_per_controller),
            f"{doors} controlled door(s) (one reader each) ÷ {s.doors_per_controller} per controller",
            ("doors_per_controller",))
        for item, dt, desc in (("maglock", "magnetic_lock", "Electromagnetic lock with bracket"),
                               ("exit_button", "exit_button", "Request-to-exit button"),
                               ("door_contact", "door_contact", "Door position contact"),
                               ("acs_psu", None, "Access control power supply with battery backup")):
            have = counts[("access_control", dt)] if dt else 0
            if doors > have:
                add("access_control", item, desc, "No.", doors - have,
                    f"one per controlled door: {doors} doors − {have} drawn")
        rfi.append({"ref": "Access control", "issue": "Door types (single/double, in/out readers, lock type) "
                    "are not stated per door", "action": "Get the door hardware schedule; locks assume one maglock per door."})

    # ---- structured cabling -----------------------------------------------------------
    outlets = n("data", "data_outlet")
    waps = n("data", "wireless_access_point")
    ports = outlets + waps + cams
    if ports:
        panels = _up(ports * (1 + s.scs_spare) / s.patch_panel_ports)
        add("data", "patch_panel", f"Cat6 patch panel, {s.patch_panel_ports} ports, loaded", "No.", panels,
            f"{outlets} outlets + {waps} access points + {cams} cameras = {ports} ports + {s.scs_spare:.0%} spare "
            f"÷ {s.patch_panel_ports}", ("patch_panel_ports", "scs_spare"))
        add("data", "cable_manager", "1U horizontal cable manager", "No.", panels, "one per patch panel")
        u = panels * 2 + _up(ports * (1 + s.switch_spare) / s.switch_ports)
        racks = max(1, _up(u * 1.3 / s.rack_u))
        add("data", "rack", f"{s.rack_u}U floor-standing rack with PDU and fans", "No.", racks,
            f"{u}U of panels, managers and switches + 30% spare ÷ {s.rack_u}U", ("rack_u",))
        add("data", "patch_cord", "Cat6 patch cord", "No.", ports * 2, "two per port (rack and user end)")
        metres, basis, averaged = _run_lengths(floors, s)
        add("data", "cat6_cable", "Cat6 U/UTP LSZH cable", "Box", _up(metres / s.box_m),
            f"{metres:.0f} m ({basis}) ÷ {s.box_m:g} m per box",
            ("box_m", "cable_wastage") + (("scs_avg_run_m",) if averaged else ()))

    if s.include_general:
        for system in sorted({k[0] for k, v in counts.items() if v}):
            add(system, "t_and_c", f"Testing, commissioning, programming, as-built drawings, O&M manuals and "
                f"training — {system.replace('_', ' ')}", "LS", 1, "in scope by request")
    return lines, list(used.values()), rfi


def _has(floor: dict, system: str) -> bool:
    return any(d["system"] == system for d in floor["drawn"])


def _run_lengths(floors: list[dict], s: DeriveSettings) -> tuple[float, str, bool]:
    """Horizontal runs to the comms room on each floor where one is on the plan,
    the average-run setting where not."""
    total, measured, assumed = 0.0, 0, 0
    for f in floors:
        server = next((r for r in f["rooms"] if r["type"] == "server"), None)
        ends = [d for d in f["drawn"] if (d["system"], d["device_type"]) in
                {("data", "data_outlet"), ("data", "wireless_access_point"), ("cctv", "camera"), ("cctv", "ptz_camera")}]
        if server and all(d["x_m"] is not None for d in ends):
            xs = [p[0] for p in server["footprint_m"]]
            ys = [p[1] for p in server["footprint_m"]]
            cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
            run = sum(abs(d["x_m"] - cx) + abs(d["y_m"] - cy) + 2 * s.fa_drop_m for d in ends)
            measured += len(ends) * f["multiplier"]
        else:
            run = s.scs_avg_run_m * len(ends)
            assumed += len(ends) * f["multiplier"]
        total += run * f["multiplier"]
    parts = []
    if measured:
        parts.append(f"{measured} run(s) measured to the comms room along the grid + drops")
    if assumed:
        parts.append(f"{assumed} run(s) at {s.scs_avg_run_m:g} m average (no comms room on the plan)")
    return (total * (1 + s.cable_wastage), "; ".join(parts) + f"; + {s.cable_wastage:.0%} wastage",
            assumed > 0)
