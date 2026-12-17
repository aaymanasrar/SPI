// ---------- the building assembled layer by layer, and a guided tour ----------
// Both only move the camera and show or hide what is already built: nothing
// here adds to the model. Any click, drag, wheel or key hands control back.

var STORY = null;

function ease(u) { u = Math.max(0, Math.min(1, u)); return u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; }

function caption(text) {
  var el = $("caption");
  if (!el) return;
  el.textContent = text || "";
  el.style.opacity = text ? "1" : "0";
}

function stopStory() {
  if (!STORY) return;
  var s = STORY;
  STORY = null;
  (s.moved || []).forEach(function (m) { m.o.position.z = m.z; m.o.scale.copy(m.s); });
  if (s.kind === "tour") {
    BLD.explode = Number($("optExplode").value);
    if (s.ghosted) $("wallMode").value = "solid";
  }
  applyBuildingOptions();
  S.devices.forEach(styleDevice);
  caption("");
  ["playBuild", "playTour"].forEach(function (id) { $(id).setAttribute("aria-pressed", "false"); });
}

function setLayers(shown) {
  $("layerList").querySelectorAll("input").forEach(function (el) { el.checked = shown.indexOf(el.id.slice(5)) >= 0; });
  $("wallMode").value = "solid";
}

// What each stage brings in, in the order a building goes up.
function buildStages() {
  var out = S.result.outputs, nDev = S.devices.filter(function (d) { return d.proposed && d.rule && !d.equipment; }).length;
  var svc = out.services, stages = [
    { layers: ["ground", "slabs"], text: "Ground and floor slabs, at the assumed storey heights" },
    { layers: ["walls"], text: "Walls, traced from the drawings at their drawn thickness" },
    { layers: ["doors", "windows"], text: "Doors and windows, each read from the evidence on the plan" },
    { layers: ["floors", "stairs"], text: "Rooms and stairs" },
    { layers: ["roof"], text: "Roof and parapet" }
  ];
  if (nDev) stages.push({ layers: ["devices"], hide: ["roof"], text: "Roof off: " + nDev + " ELV devices proposed from the rules library" });
  if (svc && svc.routes && svc.routes.length) stages.push({ layers: ["cables"], text: "Cables routed back to " + svc.equipment.length + " head-ends; clashes resolved" });
  stages.push({ layers: ["furniture"], text: "Fit-out (indicative)" });
  return stages;
}

function objectsOf(name) {
  if (name === "devices") return Object.keys(G.deviceObjs).map(function (k) { return G.deviceObjs[k]; });
  return BLD.layers[name] || [];
}

function levelIndexOf(o) {
  var p = o;
  while (p && p.parent) {
    var l = BLD.levels.find(function (x) { return x.node.group === p; });
    if (l) return l.index;
    p = p.parent;
  }
  return 0;
}

function playBuild() {
  if (!BLD.levels.length) return;
  stopStory();
  if (S.storey !== "__all__") { $("storeySel").value = "__all__"; $("storeySel").dispatchEvent(new Event("change")); }
  if (S.view !== "orbit") setView("orbit");
  var stages = buildStages(), all = [];
  stages.forEach(function (st) { all = all.concat(st.layers); });
  setLayers(all.filter(function (n) { return n !== "roof"; }));
  applyBuildingOptions();
  var moved = [];
  stages.forEach(function (st, k) {
    st.at = 0.4 + k * 1.6;
    st.objs = [];
    st.layers.forEach(function (name) {
      objectsOf(name).forEach(function (o) {
        moved.push({ o: o, z: o.position.z, s: o.scale.clone() });
        st.objs.push({ o: o, z: o.position.z, s: o.scale.clone(), lag: levelIndexOf(o) * 0.35 });
        o.visible = false;
      });
    });
  });
  fitView();
  C.dist *= 1.15; C.phi = 1.0;
  STORY = { kind: "build", t: 0, stages: stages, moved: moved, end: 0.4 + stages.length * 1.6 + 1.5 };
  $("playBuild").setAttribute("aria-pressed", "true");
}

function buildTick(dt) {
  var s = STORY;
  s.t += dt;
  C.theta += dt * 0.12;
  var now = null;
  s.stages.forEach(function (st) {
    if (s.t < st.at) return;
    now = st;
    if (st.hide && !st.hidden) {
      st.hidden = true;
      st.hide.forEach(function (n) { objectsOf(n).forEach(function (o) { o.visible = false; }); if ($("show-" + n)) $("show-" + n).checked = false; });
    }
    st.objs.forEach(function (m) {
      var u = (s.t - st.at - m.lag) / 0.9;
      if (u < 0) return;
      var e = ease(u);
      if (st.layers[0] === "devices") {
        var d = S.devices.find(function (x) { return G.deviceObjs[x.id] === m.o; });
        m.o.visible = !!d && !S.hidden[d.system];
        m.o.scale.copy(m.s).multiplyScalar(Math.max(0.001, e));
      } else {
        m.o.visible = st.layers[0] !== "cables" || !S.hidden[m.o.userData.system];
        m.o.position.z = m.z + (1 - e) * 6;
      }
    });
  });
  if (now) caption(now.text);
  if (s.t > s.end) {
    var keep = s.moved;
    STORY = null;
    keep.forEach(function (m) { m.o.position.z = m.z; m.o.scale.copy(m.s); });
    applyBuildingOptions();
    S.devices.forEach(styleDevice);
    $("playBuild").setAttribute("aria-pressed", "false");
    setTimeout(function () { if (!STORY) caption(""); }, 2500);
  }
}

// ---------- the tour ----------
function tourSteps() {
  var out = S.result.outputs, svc = out.services, steps = [];
  var box = visibleBox(), c = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
  var far = Math.max(size.x, size.z, 6) * 1.25, ground = S.storeys[0];
  var lv = (out.building || {}).levels || [];
  steps.push({ dur: 4, cam: { target: c.clone().setY(box.min.y), theta: C.theta + 0.9, phi: 1.05, dist: far * 1.15 },
    show: ["ground", "slabs", "doors", "windows", "floors", "stairs", "roof", "furniture", "devices", "cables"],
    text: (out.model || {}).project + ": " + lv.length + " level(s) proposed from the floor plans" });
  steps.push({ dur: 3.5, cam: { theta: "+0.6", phi: 0.8, dist: far },
    show: ["ground", "slabs", "doors", "windows", "floors", "stairs", "furniture", "devices", "cables"],
    text: "Roof off" });
  if (lv.length > 1) steps.push({ dur: 4, explode: 4, cam: { theta: "+0.5", phi: 0.95, dist: far * 1.2 },
    text: "Floors separated: every level's devices and cables" });
  var panel = S.devices.find(function (d) { return d.device_type === "fire_alarm_panel"; });
  var rack = S.devices.find(function (d) { return d.device_type === "telecom_rack"; });
  if (panel) steps.push({ dur: 4, explode: 0, storey: panel.storey, focus: panel, dist: 8,
    text: "Fire alarm panel beside the main entrance; each floor's loop goes out along the corridor and back" });
  if (rack) steps.push({ dur: 4, storey: rack.storey, focus: rack, dist: 9,
    text: "Telecom room: every data outlet is a home run from here, checked against the 90 m link limit" });
  // The room with the most devices, and one detector in it.
  var best = null, n = 0;
  S.rooms.forEach(function (r) {
    if (r.storey !== (ground && ground.name)) return;
    var k = S.devices.filter(function (d) { return roomOf(d) === r && !d.equipment; }).length;
    if (k > n) { n = k; best = r; }
  });
  if (best) {
    var det = S.devices.find(function (d) { return roomOf(d) === best && d.device_type === "smoke_detector"; });
    steps.push({ dur: 4.5, storey: best.storey, focus: det || null, room: best, dist: 11,
      text: best.label + ": " + n + " devices" + (det ? " — " + det.basis : "") });
  }
  var rv = svc && svc.review;
  if (rv) {
    var fix = (rv.corrections || []).find(function (c) { return c.ref && deviceById(c.ref); });
    if (fix) {
      var d = deviceById(fix.ref);
      steps.push({ dur: 4.5, storey: d.storey, focus: d, dist: 6, text: "Review corrected: " + fix.what });
    }
    var last = rv.passes[rv.passes.length - 1], open = last.checks.filter(function (c) { return c.status === "fail"; });
    var item = open.length && open[0].items[0];
    if (item) steps.push({ dur: 5, storey: item.storey, point: item.at, dist: 9,
      text: "Left for a person: " + open[0].title.toLowerCase() + " — " + item.note });
    steps.push({ dur: 4.5, storey: "__all__", cam: { target: c.clone().setY(box.min.y), theta: "+0.7", phi: 0.9, dist: far },
      text: "Review: " + last.tally.pass + " checks pass, " + last.tally.fail + " need a person, "
        + last.tally.not_checked + " cannot be checked from a plan — see Services & review" });
  }
  return steps;
}

function playTour() {
  if (!BLD.levels.length) return;
  stopStory();
  if (S.view !== "orbit") setView("orbit");
  if (S.storey !== "__all__") { $("storeySel").value = "__all__"; $("storeySel").dispatchEvent(new Event("change")); }
  fitView();
  STORY = { kind: "tour", steps: tourSteps(), i: -1, t: 0 };
  $("playTour").setAttribute("aria-pressed", "true");
  nextTourStep();
}

function nextTourStep() {
  var s = STORY;
  s.i++;
  s.t = 0;
  var st = s.steps[s.i];
  if (!st) { stopStory(); return; }
  // From where the camera is now, before a storey change refits it.
  s.from = { target: C.target.clone(), theta: C.theta, phi: C.phi, dist: C.dist, explode: BLD.explode };
  if (st.storey && st.storey !== S.storey) { $("storeySel").value = st.storey; $("storeySel").dispatchEvent(new Event("change")); }
  if (st.show) { setLayers(st.show); applyBuildingOptions(); }
  if (st.storey && st.storey !== "__all__") {
    ["show-roof", "show-ceilings"].forEach(function (id) { $(id).checked = false; });
    applyBuildingOptions();
  }
  var to = { target: s.from.target.clone(), theta: s.from.theta, phi: s.from.phi, dist: s.from.dist };
  if (st.cam) {
    if (st.cam.target) to.target = st.cam.target;
    if (st.cam.theta != null) to.theta = typeof st.cam.theta === "string" ? s.from.theta + Number(st.cam.theta) : st.cam.theta;
    if (st.cam.phi != null) to.phi = st.cam.phi;
    if (st.cam.dist != null) to.dist = st.cam.dist;
  }
  var at = st.focus ? [st.focus.x_m, st.focus.y_m, st.focus.z_m] : st.point ? st.point
    : st.room ? [st.room.center[0], st.room.center[1], st.room.base] : null;
  if (at) {
    to.target = toWorld(at[0], at[1], at[2]);
    to.dist = st.dist || 9;
    // A wall device is seen from the side, with the wall and door around it;
    // a ceiling device and a room from above.
    var base = storeyBase(st.storey && st.storey !== "__all__" ? st.storey : S.storeys[0].name);
    var onWall = st.focus && st.focus.z_m - base < 2.5 && !st.focus.equipment;
    to.phi = onWall ? 0.7 : 0.85;
    if (onWall) to.dist = Math.max(to.dist, 8);
    // Close in, the walls go see-through so the room around the device stays readable.
    $("wallMode").value = "ghost";
    s.ghosted = true;
    applyBuildingOptions();
    to.theta = s.from.theta + 0.4;
  }
  s.to = to;
  if (st.focus) select({ kind: "device", ref: st.focus });
  else if (st.room) select({ kind: "room", ref: st.room });
  else if (st.point && G.marker) {
    var p = L(st.point[0], st.point[1], st.point[2]);
    G.marker.position.set(p[0], p[1], p[2] + 0.05);
    G.marker.scale.setScalar(1.2);
    G.marker.visible = true;
  }
  caption(st.text);
}

function tourTick(dt) {
  var s = STORY, st = s.steps[s.i];
  s.t += dt;
  var u = ease(Math.min(1, s.t / Math.min(2.2, st.dur * 0.6)));
  C.target.lerpVectors(s.from.target, s.to.target, u);
  C.theta = s.from.theta + (s.to.theta - s.from.theta) * u + s.t * 0.03;
  C.phi = s.from.phi + (s.to.phi - s.from.phi) * u;
  C.dist = s.from.dist + (s.to.dist - s.from.dist) * u;
  if (st.explode != null) {
    BLD.explode = s.from.explode + (st.explode - s.from.explode) * u;
    BLD.levels.forEach(function (l) { l.node.group.position.z = l.index * BLD.explode; });
  }
  if (s.t >= st.dur) nextTourStep();
}

function storyTick(dt) {
  if (!STORY) return;
  if (STORY.kind === "build") buildTick(dt); else tourTick(dt);
}

function wireStory() {
  var chip = $("storyChip");
  if (!chip) return;
  chip.style.display = BLD.levels.length ? "flex" : "none";
  if (chip.dataset.wired) return;
  chip.dataset.wired = "1";
  $("playBuild").addEventListener("click", function () { if (STORY && STORY.kind === "build") stopStory(); else playBuild(); });
  $("playTour").addEventListener("click", function () { if (STORY && STORY.kind === "tour") stopStory(); else playTour(); });
  // Any hand on the controls ends the show.
  var cv = $("canvas");
  ["pointerdown", "wheel", "keydown"].forEach(function (ev) { cv.addEventListener(ev, function () { stopStory(); }, { passive: true }); });
}
