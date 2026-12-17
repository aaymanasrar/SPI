// ---------- services: cable routes, head-ends, clashes and the review ----------
// Drawn from result.outputs.services (engines/craft/bim/prototype/routing.py).
// Every route is a proposal on top of a proposal: the lengths are there to
// check a rule against, not to price. The page says so wherever it shows one.

var SVC = { meshes: [], marks: [], review: null };

var KIND_LABEL = { home_run: "home runs", loop: "loops", backbone: "backbone" };

// One mesh per route: a square-section run per straight piece, merged.
function runMesh(points, radius, color) {
  var pos = [], nor = [], q = new THREE.Quaternion(), X = new THREE.Vector3(1, 0, 0);
  for (var i = 0; i < points.length - 1; i++) {
    var a = L(points[i][0], points[i][1], points[i][2]), b = L(points[i + 1][0], points[i + 1][1], points[i + 1][2]);
    var A = new THREE.Vector3(a[0], a[1], a[2]), B = new THREE.Vector3(b[0], b[1], b[2]);
    var len = A.distanceTo(B);
    if (len < 1e-4) continue;
    var g = new THREE.BoxGeometry(len + radius * 2, radius * 2, radius * 2).toNonIndexed();
    q.setFromUnitVectors(X, B.clone().sub(A).normalize());
    g.applyMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(q));
    g.translate((A.x + B.x) / 2, (A.y + B.y) / 2, (A.z + B.z) / 2);
    pos.push.apply(pos, g.attributes.position.array);
    nor.push.apply(nor, g.attributes.normal.array);
    g.dispose();
  }
  if (!pos.length) return null;
  var geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3));
  return new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: new THREE.Color(color), roughness: 0.6 }));
}

function buildServices() {
  SVC.meshes = []; SVC.marks = [];
  var s = S.result.outputs.services;
  SVC.review = s ? s.review : null;
  if (!s || !s.routes) return;
  s.routes.forEach(function (r) {
    var col = sysColor(r.system), rad = r.kind === "backbone" ? 0.035 : r.kind === "loop" ? 0.022 : 0.012;
    var m = runMesh(r.points, rad, col);
    if (!m) return;
    var group = new THREE.Group();
    group.add(m);
    (r.spurs || []).forEach(function (sp) { var x = runMesh(sp, 0.01, col); if (x) group.add(x); });
    group.userData = { kind: "route", id: r.id, system: r.system };
    m.userData = { kind: "route", id: r.id };
    storeyNode(r.storey).overlay.add(group);
    SVC.meshes.push(group);
    layer("cables", group);
  });
  // Where the first layout clashed, and the devices the review moved.
  var first = s.review && s.review.passes[0];
  if (first) first.checks.forEach(function (c) {
    if (["ROUTE-CLASH", "DEVICE-CLASH"].indexOf(c.code) < 0) return;
    c.items.forEach(function (it) {
      if (!it.at) return;
      var m = new THREE.Mesh(new THREE.SphereGeometry(c.code === "ROUTE-CLASH" ? 0.12 : 0.16, 12, 8),
        new THREE.MeshBasicMaterial({ color: new THREE.Color(css("--bad") || "#d33"), transparent: true, opacity: 0.85, depthTest: false }));
      var p = L(it.at[0], it.at[1], it.at[2]);
      m.position.set(p[0], p[1], p[2]);
      m.renderOrder = 9;
      m.visible = false;
      storeyNode(it.storey).overlay.add(m);
      SVC.marks.push(m);
    });
  });
}

function applyServices() {
  var on = $("show-cables") ? $("show-cables").checked : true;
  SVC.meshes.forEach(function (g) { g.visible = on && !S.hidden[g.userData.system]; });
  var mk = $("svcMarks") && $("svcMarks").checked;
  SVC.marks.forEach(function (m) { m.visible = !!mk; });
}

var STATUS = { pass: ["ok-t", "pass"], fail: ["bad-t", "fail"], review: ["warn-t", "check"], not_checked: ["note", "not checked"] };

function renderServices() {
  var s = S.result.outputs.services, el = $("svcInfo"), sec = $("svcSection");
  if (!s || !s.review) { if (sec) sec.style.display = "none"; return; }
  sec.style.display = "block";
  var passes = s.review.passes, first = passes[0], last = passes[passes.length - 1];
  var firstOf = {};
  first.checks.forEach(function (c) { firstOf[c.code] = c; });
  var heads = (s.equipment || []).map(function (e) {
    return '<li><a href="#" data-dev="' + esc(e.id) + '">' + esc(words(e.device_type)) + "</a> · " + esc(e.space) + ", " + esc(e.storey) + "</li>";
  }).join("");
  var totals = (s.totals || []).map(function (t) {
    return "<tr><td>" + esc(words(t.system)) + " <span class=\"note\">" + esc(KIND_LABEL[t.kind] || t.kind) + "</span></td>"
      + '<td class="num">' + t.runs + '</td><td class="num">' + fmt(t.length_m, 0) + '</td><td class="num">' + t.penetrations + "</td></tr>";
  }).join("");
  var checks = last.checks.map(function (c, i) {
    var st = STATUS[c.status] || STATUS.review, was = firstOf[c.code];
    var changed = was && was.status !== c.status ? '<span class="note"> (was ' + esc(STATUS[was.status][1]) + ")</span>" : "";
    var items = (c.items.length ? c.items : (was && was.status !== c.status ? was.items : [])).slice(0, 40);
    return '<li><span class="' + st[0] + '">' + st[1] + "</span> <b>" + esc(c.title) + "</b>" + changed
      + '<div class="note" style="margin:2px 0 0"><span class="mono">' + esc(c.rule) + "</span> · " + esc(c.detail) + "</div>"
      + (items.length ? "<details><summary>" + items.length + (c.items.length ? " to look at" : " found and fixed") + "</summary><ul class=\"flat\">"
        + items.map(function (it, k) { return '<li><a href="#" data-chk="' + i + '" data-it="' + k + '" data-from="' + (c.items.length ? "last" : "first") + '">' + esc(it.note) + "</a> <span class=\"note\">" + esc(it.storey) + "</span></li>"; }).join("")
        + "</ul></details>" : "")
      + "</li>";
  }).join("");
  var fixes = (s.review.corrections || []).map(function (c) {
    return "<li>" + (c.ref && deviceById(c.ref) ? '<a href="#" data-dev="' + esc(c.ref) + '">' + esc(c.what) + "</a>" : esc(c.what))
      + ' <span class="note mono">' + esc(c.check) + "</span></li>";
  }).join("");
  var tally = function (p) { return p.tally.pass + " pass · " + p.tally.fail + " fail · " + (p.tally.review || 0) + " to check · " + p.tally.not_checked + " not checked"; };
  el.innerHTML = '<div class="banner info">Head-ends, routes and lengths are proposals from the plan, made to check rules against — not a containment design or a BOQ.</div>'
    + "<h3>Head-ends</h3><ul class=\"flat\">" + heads + "</ul>"
    + '<table class="res"><thead><tr><th>Service</th><th class="num">Runs</th><th class="num">m</th><th class="num">Walls crossed</th></tr></thead><tbody>' + totals + "</tbody></table>"
    + (s.clashes ? '<p class="note">Clashes: ' + s.clashes.initial + " where services shared a path at one height in the first layout; "
      + s.clashes.remaining + " after giving each its own lane and tier.</p>" : "")
    + '<label class="chk"><input type="checkbox" id="svcMarks"> Mark where the first layout clashed</label>'
    + "<h3>Review</h3>"
    + '<dl class="kv"><dt>' + esc(first.name) + "</dt><dd>" + tally(first) + "</dd><dt>" + esc(last.name) + "</dt><dd>" + tally(last) + "</dd></dl>"
    + '<ul class="flat checks">' + checks + "</ul>"
    + (fixes ? "<h3>What the review changed</h3><ul class=\"flat\">" + fixes + "</ul>" : "");
  $("svcMarks").addEventListener("change", applyServices);
  el.querySelectorAll("[data-dev]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var d = deviceById(a.getAttribute("data-dev"));
      if (d) flyTo(d.storey, [d.x_m, d.y_m, d.z_m], d);
    });
  });
  el.querySelectorAll("[data-chk]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var pass = a.getAttribute("data-from") === "first" ? first : last;
      var c = last.checks[Number(a.getAttribute("data-chk"))];
      if (pass === first) c = firstOf[c.code];
      var it = c.items[Number(a.getAttribute("data-it"))];
      flyTo(it.storey, it.at, deviceById(it.ref));
    });
  });
}

// Go to a point on a storey: that storey alone, roof and ceilings off, close in.
function flyTo(storey, at, device) {
  if (storey && S.storey !== storey && S.storeys.some(function (s) { return s.name === storey; })) {
    $("storeySel").value = storey;
    $("storeySel").dispatchEvent(new Event("change"));
  }
  ["show-roof", "show-ceilings"].forEach(function (id) { if ($(id)) $(id).checked = false; });
  applyBuildingOptions();
  if (S.view === "walk") setView("orbit");
  var v = toWorld(at[0], at[1], at[2]);
  v.y += explodeOffset(storey);
  C.target.copy(v);
  C.dist = 9; C.planZoom = 6; C.phi = Math.min(C.phi, 0.95);
  if (device) select({ kind: "device", ref: device });
  else if (G.marker) {
    var p = L(at[0], at[1], at[2]);
    G.marker.position.set(p[0], p[1], p[2] + 0.05 + explodeOffset(storey));
    G.marker.scale.setScalar(1.2);
    G.marker.visible = true;
  }
}
