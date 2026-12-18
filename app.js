/* ==========================================================================
   北美 BHS 供应商寻源平台 · 前端渲染
   数据：intel.json / supplier-map.json（SQLite 导出物）
   file:// 下走 window.__INTEL__ / window.__SUPPLIERMAP__（build_offline.py 内联）
   ========================================================================== */
(function () {
  "use strict";

  var CAT = { fabricator: "钣金加工商", installer: "安装承包商" };
  var STATE = { cat: "all", state: "all", evidence: "all", process: "all", watchOnly: false, q: "" };
  var INTEL = null, MAP = null, SRC_INDEX = {};
  var mapView = { k: 1, cx: 0.5, cy: 0.5 };
  var mapDragMoved = false;
  var STATE_NAMES = {
    AL: "Alabama", AK: "Alaska", AZ: "Arizona", AR: "Arkansas", CA: "California", CO: "Colorado",
    CT: "Connecticut", DE: "Delaware", FL: "Florida", GA: "Georgia", HI: "Hawaii", ID: "Idaho",
    IL: "Illinois", IN: "Indiana", IA: "Iowa", KS: "Kansas", KY: "Kentucky", LA: "Louisiana",
    ME: "Maine", MD: "Maryland", MA: "Massachusetts", MI: "Michigan", MN: "Minnesota",
    MS: "Mississippi", MO: "Missouri", MT: "Montana", NE: "Nebraska", NV: "Nevada",
    NH: "New Hampshire", NJ: "New Jersey", NM: "New Mexico", NY: "New York",
    NC: "North Carolina", ND: "North Dakota", OH: "Ohio", OK: "Oklahoma", OR: "Oregon",
    PA: "Pennsylvania", RI: "Rhode Island", SC: "South Carolina", SD: "South Dakota",
    TN: "Tennessee", TX: "Texas", UT: "Utah", VT: "Vermont", VA: "Virginia", WA: "Washington",
    WV: "West Virginia", WI: "Wisconsin", WY: "Wyoming", DC: "District of Columbia"
  };
  /* ── 专员跟进 / RFQ 本地台账 ──────────────────────────────────────── */
  var TRACK_KEY = "pteris.track.v1", RFQ_KEY = "pteris.rfq.v1", DEL_KEY = "pteris.deleted.v1";
  var STAGES = [["S0", "待初筛"], ["S1", "待验证"], ["S2", "验证中"], ["S3", "已审厂"], ["S4", "已准入"],
    ["S5", "试单中"], ["S6", "合格供方"], ["H", "暂缓"], ["R", "淘汰"]];
  var TRACK_FIELDS = [["evidence", "已具备证据"], ["gap", "进下一状态的缺口"], ["next", "下一步动作"],
    ["quote", "报价可采信度"], ["owner", "负责人"], ["note", "备注"]];
  var TRACK = [], DELETED = [], RFQ = null, STORE_OK = true, saveTimer = null;

  function storeGet(k, dflt) {
    try { var s = window.localStorage.getItem(k); return s ? JSON.parse(s) : dflt; }
    catch (e) { STORE_OK = false; return dflt; }
  }
  function storeSet(k, v) {
    try { window.localStorage.setItem(k, JSON.stringify(v)); STORE_OK = true; return true; }
    catch (e) { STORE_OK = false; return false; }
  }
  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function todayStr() { var d = new Date(); return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate()); }
  function stageLabel(k) { for (var i = 0; i < STAGES.length; i++) if (STAGES[i][0] === k) return STAGES[i][0] + " " + STAGES[i][1]; return k || "未设"; }
  function stageBadge(k) { return k === "S6" ? "ok" : (k === "H" ? "warn" : (k === "R" ? "muted" : "info")); }
  function byId(id) {
    for (var i = 0; i < INTEL.supplier_links.length; i++) if (INTEL.supplier_links[i].id === id) return INTEL.supplier_links[i];
    return null;
  }
  function findTrack(id) { for (var i = 0; i < TRACK.length; i++) if (TRACK[i].id === id) return TRACK[i]; return null; }
  function loadTrack() { var d = storeGet(TRACK_KEY, []); TRACK = Array.isArray(d) ? d : []; }
  function loadDeleted() { var d = storeGet(DEL_KEY, []); DELETED = Array.isArray(d) ? d : []; }
  function saveDeleted() { storeSet(DEL_KEY, DELETED); }
  function isHidden(id) {
    for (var i = 0; i < DELETED.length; i++) if (DELETED[i] === id) return true;
    return !!findTrack(id);
  }

  /* 撤回提示条 */
  var toastTimer = null;
  function toast(msg, undo) {
    var box = $("#toast"), txt = $("#toast-msg"), btn = $("#toast-undo");
    if (!box) return;
    txt.textContent = msg;
    box.hidden = false;
    box.classList.add("is-on");
    if (btn) {
      btn.hidden = !undo;
      btn.onclick = undo ? function () {
        undo(); hideToast(); toast("已撤回", null);
      } : null;
    }
    clearTimeout(toastTimer);
    toastTimer = setTimeout(hideToast, 10000);
  }
  function hideToast() {
    var box = $("#toast");
    if (!box) return;
    box.classList.remove("is-on");
    setTimeout(function () { box.hidden = true; }, 220);
  }

  /* 确认弹窗 */
  function askConfirm(title, text, okText) {
    return new Promise(function (resolve) {
      var dlg = $("#confirm-dialog");
      if (!dlg || !dlg.showModal) { resolve(window.confirm(text)); return; }
      $("#cf-title").textContent = title;
      $("#cf-text").textContent = text;
      $("#cf-ok").textContent = okText || "确认";
      function done(v) {
        dlg.close();
        $("#cf-ok").onclick = null; $("#cf-cancel").onclick = null;
        dlg.oncancel = null; dlg.onclick = null;
        resolve(v);
      }
      $("#cf-ok").onclick = function () { done(true); };
      $("#cf-cancel").onclick = function () { done(false); };
      dlg.oncancel = function (e) { e.preventDefault(); done(false); };
      dlg.onclick = function (e) { if (e.target === dlg) done(false); };
      dlg.showModal();
    });
  }

  function deleteSupplier(id) {
    var r = byId(id);
    if (!r) return;
    askConfirm("从供应链清单删除", "删除「" + r.name + "」后，它不再出现在供应链清单里。删除后 10 秒内可以点「撤回」恢复，记录本身不会被改动。", "删除").then(function (ok) {
      if (!ok) return;
      DELETED.push(id); saveDeleted(); renderTable(); renderMap();
      toast("已从清单删除「" + r.name + "」", function () {
        DELETED = DELETED.filter(function (x) { return x !== id; });
        saveDeleted(); renderTable(); renderMap();
      });
    });
  }
  function saveTrack() { storeSet(TRACK_KEY, TRACK); var w = $("#tr-warn"); if (w) w.hidden = STORE_OK; }
  function autoGrow(el) { if (!el) return; el.style.height = "auto"; el.style.height = Math.min(el.scrollHeight || 24, 150) + "px"; }

  var PROC_CN = {
    laser: "激光下料", bending: "折弯", welding: "焊接", brushing: "拉丝",
    coating: "表面处理", assembly: "装配", drilling: "钻孔", machining: "机加工", punching: "冲压"
  };

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function esc(s) {
    return String(s === null || s === undefined ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }
  function dash(s) { return (!s || s === "未披露" || s === "null") ? "未披露" : s; }
  function num(v) { return (v === null || v === undefined || v === "") ? "—" : v; }
  function cap(rec) {
    var c = rec.capability_json;
    if (!c) return {};
    if (typeof c === "string") { try { return JSON.parse(c); } catch (e) { return; } }
    return c;
  }
  function scoreTotal(r) { return (r.score_vertical || 0) + (r.score_process || 0); }
  function evidenceBadge(r) {
    if (r.watchlist) return '<span class="badge warn">观察名单</span>';
    return r.evidence_level === "已核实" ? '<span class="badge ok">已核实</span>' : '<span class="badge muted">待核实</span>';
  }
  function catBadge(cat) {
    return '<span class="badge ' + (cat === "fabricator" ? "info" : "ok") + '">' + (CAT[cat] || cat) + "</span>";
  }
  function loc(r) {
    var city = r.city && r.city !== "未披露" ? r.city : "未披露";
    return city + (r.state && r.state !== "未披露" ? ", " + r.state : "");
  }
  function stateName(abbr) { return STATE_NAMES[abbr] || abbr; }
  function byId(id) {
    for (var i = 0; i < INTEL.supplier_links.length; i++) {
      if (INTEL.supplier_links[i].id === id) return INTEL.supplier_links[i];
    }
    return null;
  }
  function byName(name) {
    for (var i = 0; i < INTEL.supplier_links.length; i++) {
      if (INTEL.supplier_links[i].name === name) return INTEL.supplier_links[i];
    }
    return null;
  }

  /* ── 数据加载 ─────────────────────────────────────────────────────── */
  function load() {
    var p1 = window.__INTEL__ ? Promise.resolve(window.__INTEL__)
      : fetch("intel.json").then(function (r) { return r.json(); });
    var p2 = window.__SUPPLIERMAP__ ? Promise.resolve(window.__SUPPLIERMAP__)
      : fetch("supplier-map.json").then(function (r) { return r.json(); })
          .catch(function () { return { states: [], points: [] }; });
    return Promise.all([p1, p2]);
  }

  /* ── KPI ──────────────────────────────────────────────────────────── */
  function renderKPI() {
    var links = INTEL.supplier_links;
    var fab = links.filter(function (r) { return r.vendor_category === "fabricator"; });
    var ins = links.filter(function (r) { return r.vendor_category === "installer"; });
    var ok = links.filter(function (r) { return r.evidence_level === "已核实" && !r.watchlist; });
    var states = {};
    links.forEach(function (r) { if (r.state && r.state !== "未披露") states[r.state] = 1; });
    var box = $("#kpis");
    if (!box) return;
    var watch = links.filter(function (r) { return r.watchlist; });
    box.innerHTML = [
      [String(links.length), "家候选供应商"],
      [String(fab.length), "品类 A · 钣金加工商"],
      [String(ins.length), "品类 B · 安装承包商"],
      [String(ok.length), "已核实 · 可入短名单"],
      [String(watch.length), "观察名单（出局保留）"],
      [String(Object.keys(states).length), "个州 / 覆盖州数"]
    ].map(function (k, i) {
      var cls = i === 3 ? "kpi accent" : (i === 4 ? "kpi warn" : "kpi");
      return '<div class="' + cls + '"><b>' + k[0] + "</b><span>" + k[1] + "</span></div>";
    }).join("");
    $$("[data-asof]").forEach(function (el) { el.textContent = INTEL.asof || ""; });
  }

  /* ── 地图 ─────────────────────────────────────────────────────────── */
  /* 地图点位只反映「供应链清单里还在」的供应商：清单里删掉的，点位跟着消失 */
  function keptNames(p) {
    return (p.names || []).filter(function (nm) {
      var r = byName(nm);
      if (!r) return false;
      return DELETED.indexOf(r.id) < 0;
    });
  }
  var cullTimer = 0;
  /* 标签摆放：每个点位按「右 → 左 → 上 → 下」四个候选位置试摆，
     与已摆好的标签或其它点位冲突就换下一个位置，四处都放不下才隐藏（悬停/聚焦仍显示）。 */
  function cullMapLabels(host) {
    if (!host) return 0;
    var u = 1 / (mapView.k || 1), LH = 9.8 * u, fs = 8 * u;
    var items = [], placed = [], hidden = 0;
    $$(".pin", host).forEach(function (g, idx) {
      var ts = $$("text", g);
      if (!ts.length) return;
      var pri = ((g.classList.contains("ok") ? 0 : 2) + (g.classList.contains("multi") ? 0 : 1)) * 10000 + idx;
      items.push({ g: g, ts: ts, pri: pri });
      var core = g.querySelector(".core");
      if (core) {
        var cr = core.getBoundingClientRect();
        placed.push([cr.left - 1, cr.top - 1, cr.right + 1, cr.bottom + 1]);
      }
    });
    function place(it, c) {
      var n = it.ts.length;
      it.ts.forEach(function (t, i) {
        var x, y, anc;
        if (c === 0) { x = 9 * u; y = 3.4 * u - (n - 1) * LH / 2 + i * LH; anc = "start"; }
        else if (c === 1) { x = -9 * u; y = 3.4 * u - (n - 1) * LH / 2 + i * LH; anc = "end"; }
        else if (c === 2) { x = 0; y = -5 * u - (n - 1 - i) * LH; anc = "middle"; }
        else { x = 0; y = 13 * u + fs * 0.86 + i * LH; anc = "middle"; }
        t.setAttribute("x", x.toFixed(1));
        t.setAttribute("y", y.toFixed(1));
        t.setAttribute("text-anchor", anc);
      });
    }
    function boxOf(it) {
      var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      it.ts.forEach(function (t) {
        var r = t.getBoundingClientRect();
        if (!r.width) return;
        x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top);
        x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom);
      });
      return x1 < x0 ? null : [x0, y0, x1, y1];
    }
    function hit(b) {
      for (var i = 0; i < placed.length; i++) {
        var q = placed[i];
        if (b[0] < q[2] && b[2] > q[0] && b[1] < q[3] && b[3] > q[1]) return true;
      }
      return false;
    }
    items.sort(function (a, b) { return a.pri - b.pri; });
    items.forEach(function (it) {
      var done = false;
      for (var c = 0; c < 4 && !done; c++) {
        place(it, c);
        var b = boxOf(it);
        if (b && !hit(b)) { placed.push(b); it.g.classList.remove("label-off"); done = true; }
      }
      if (!done) { place(it, 0); it.g.classList.add("label-off"); hidden++; }
    });
    return hidden;
  }
  var relabelTimer = 0, pendingRelabel = false, drag = null;
  function scheduleRelabel() {
    clearTimeout(relabelTimer);
    relabelTimer = setTimeout(function () {
      if (drag) { pendingRelabel = true; return; }
      renderMap();
    }, 150);
  }
  function scheduleCull(host) {
    clearTimeout(cullTimer);
    cullTimer = setTimeout(function () { cullMapLabels(host || $("#supplier-us-map")); }, 90);
  }
  function shortName(nm, max) {
    nm = String(nm || "");
    return nm.length > max ? nm.slice(0, max - 1).replace(/[\s,.;:'&-]+$/, "") + "\u2026" : nm;
  }
  function pinKind(p) {
    var recs = keptNames(p).map(byName).filter(Boolean);
    if (!recs.length) return null;
    if (recs.every(function (r) { return r.watchlist; })) return "watch";
    return p.kind === "ok" ? "ok" : "todo";
  }
  function renderMap() {
    var host = $("#supplier-us-map");
    if (!host || !MAP) return;
    var parts = ['<svg viewBox="' + (MAP.viewBox || "0 0 1000 626") + '" role="img" aria-label="美国供应商分布地图"><g class="states">'];
    (MAP.states || []).forEach(function (s) {
      parts.push('<path class="state" data-state="' + esc(s.n) + '" d="' + s.d + '"><title>' + esc(s.n) + "</title></path>");
    });
    parts.push('</g><g class="pins">');
    var shown = 0;
    (MAP.points || []).forEach(function (p, i) {
      var kind = pinKind(p);
      if (!kind) return;                 // 该点位上的供应商已在清单里被删除
      shown++;
      var recs = keptNames(p).map(byName).filter(Boolean);
      var multi = recs.length > 1;
      var shownNames = recs.slice(0, 3).map(function (r) { return shortName(r.name, multi ? 26 : 32); });
      if (recs.length > 3) shownNames.push("\u2026 等 " + recs.length + " 家");
      var u = 1 / (mapView.k || 1);              // 标签反向缩放：屏幕上字号恒定
      var LH = 9.8 * u, y0 = 3.4 * u - (shownNames.length - 1) * LH / 2;
      var labelSvg = shownNames.map(function (nm, k) {
        return '<text x="' + (9 * u).toFixed(1) + '" y="' + (y0 + k * LH).toFixed(1) +
          '" font-size="' + (8 * u).toFixed(2) + '">' + esc(nm) + "</text>";
      }).join("");
      var tip = recs.map(function (r) {
        return r.name + (r.city && r.city !== "未披露" ? " \u00b7 " + r.city : "") + (r.state && r.state !== "未披露" ? ", " + r.state : "");
      }).join("\n");
      parts.push(
        '<g class="pin ' + kind + (multi ? " multi" : "") + '" data-pin="' + i + '" transform="translate(' + p.x + "," + p.y + ')" tabindex="0" role="button">' +
        '<title>' + esc(tip) + "</title>" +
        '<circle class="halo" r="' + (11 * u).toFixed(1) + '"></circle>' +
        '<circle class="core" r="' + (4.6 * u).toFixed(1) + '"></circle>' + labelSvg +
        "</g>");
    });
    parts.push("</g></svg>");
    host.innerHTML = parts.join("");
    $$(".pin", host).forEach(function (g) {
      var p = MAP.points[+g.getAttribute("data-pin")];
      g.addEventListener("click", function () { if (mapDragMoved) return; openPin(p); });
      g.addEventListener("keydown", function (e) { if (e.key === "Enter") openPin(p); });
      g.addEventListener("mouseenter", function () {
        keptNames(p).forEach(function (nm) {
          var r = byName(nm);
          if (!r || !r.state) return;
          var el = host.querySelector('.state[data-state="' + stateName(r.state) + '"]');
          if (el) el.classList.add("hl");
        });
      });
      g.addEventListener("mouseleave", function () {
        $$(".state.hl", host).forEach(function (el) { el.classList.remove("hl"); });
      });
    });
    var foot = $("#map-foot");
    if (foot) {
      var un = (MAP.unlocated || []).length;
      var hiddenPins = (MAP.points || []).length - shown;
      foot.innerHTML = "<span>点位 " + shown + " 个 · 标注为供应商英文名 · 美国 48 州 Albers 等积投影</span>" +
        "<span>" + (un ? "未定位 " + un + " 家（总部地址未公开）" : "全部记录已定位") +
        (hiddenPins > 0 ? " · 已从清单删除 " + DELETED.length + " 家，数据点已同步移除" : "") + "</span>" +
        '<span class="map-hint">拖动平移 · 滚轮缩放 · 点击点位看详情</span>';
    }
    applyMapView();
    bindMapSvg(host);
    scheduleCull(host);
  }
  function openPin(p) {
    var names = keptNames(p);
    if (!names.length) return;
    var group = names.map(byName).filter(Boolean);
    openDialog(group[0], group.length > 1 ? { group: group } : null);
  }
  function mapBase() {
    return (MAP && MAP.viewBox ? MAP.viewBox : "0 0 1000 626").split(/\s+/).map(Number);
  }
  function applyMapView() {
    var svg = $("#supplier-us-map svg");
    if (!svg) return;
    var b = mapBase(), w = b[2], h = b[3];
    var nw = w / mapView.k, nh = h / mapView.k;
    var cx = b[0] + mapView.cx * w, cy = b[1] + mapView.cy * h;
    var nx = Math.min(Math.max(cx - nw / 2, b[0]), b[0] + w - nw);
    var ny = Math.min(Math.max(cy - nh / 2, b[1]), b[1] + h - nh);
    mapView.cx = (nx + nw / 2 - b[0]) / w;
    mapView.cy = (ny + nh / 2 - b[1]) / h;
    svg.setAttribute("viewBox", [nx, ny, nw, nh].map(function (v) { return v.toFixed(1); }).join(" "));
    scheduleCull();
  }
  function bindMapControls() {
    var ctrl = $("#us-map-ctrl");
    if (ctrl && !ctrl.getAttribute("data-bound")) {
      ctrl.setAttribute("data-bound", "1");
      ctrl.addEventListener("click", function (e) {
        var act = e.target.getAttribute && e.target.getAttribute("data-map-act");
        if (!act) return;
        if (act === "in") mapView.k = Math.min(6, mapView.k * 1.3);
        if (act === "out") mapView.k = Math.max(1, mapView.k / 1.3);
        if (act === "reset") { mapView.k = 1; mapView.cx = 0.5; mapView.cy = 0.5; }
        applyMapView();
        scheduleRelabel();
      });
    }
  }

  /* 地图 SVG 的拖动 / 滚轮绑定：每次 renderMap 重建 SVG 后都要重新调用，
     否则缩放触发重建后，新 SVG 上没有 pointerdown，拖动就失效了。 */
  function bindMapSvg(hostEl) {
    var host = hostEl || $("#supplier-us-map");
    var svg = host && host.querySelector("svg");
    if (!svg || svg.getAttribute("data-bound")) return;
    svg.setAttribute("data-bound", "1");
    function onPointerMove(e) {
      if (!drag) return;
      var b = mapBase(), scale = drag.vb[2] / (svg.clientWidth || 1);
      var dx = (e.clientX - drag.x) * scale, dy = (e.clientY - drag.y) * scale;
      var moved = Math.abs(e.clientX - drag.x) + Math.abs(e.clientY - drag.y);
      if (moved > drag.moved) drag.moved = moved;
      // 允许 8% 的越界余量：即使当前是 1 倍（整幅可见）也能拖动，松手后回弹
      var overX = b[2] * 0.08, overY = b[3] * 0.08;
      var nx = Math.min(Math.max(drag.vb[0] - dx, b[0] - overX), b[0] + b[2] - drag.vb[2] + overX);
      var ny = Math.min(Math.max(drag.vb[1] - dy, b[1] - overY), b[1] + b[3] - drag.vb[3] + overY);
      mapView.cx = (nx + drag.vb[2] / 2 - b[0]) / b[2];
      mapView.cy = (ny + drag.vb[3] / 2 - b[1]) / b[3];
      svg.setAttribute("viewBox", [nx, ny, drag.vb[2], drag.vb[3]].map(function (v) { return v.toFixed(1); }).join(" "));
      if (drag.moved > 4 && e.cancelable) e.preventDefault();
    }
    function onPointerUp() {
      if (!drag) return;
      window.removeEventListener("pointermove", onPointerMove);
      window.removeEventListener("pointerup", onPointerUp);
      window.removeEventListener("pointercancel", onPointerUp);
      if (drag.moved > 4) mapDragMoved = true;   // 拖动过就不当作点击
      drag = null;
      svg.classList.remove("dragging");
      settleView(svg);
      if (pendingRelabel) { pendingRelabel = false; scheduleRelabel(); }
    }
    function settleView(svgEl) {
      var b = mapBase();
      var vb = (svgEl.getAttribute("viewBox") || "").split(/\s+/).map(Number);
      if (vb.length < 4) return;
      var nx = Math.min(Math.max(vb[0], b[0]), b[0] + b[2] - vb[2]);
      var ny = Math.min(Math.max(vb[1], b[1]), b[1] + b[3] - vb[3]);
      if (Math.abs(nx - vb[0]) < 0.3 && Math.abs(ny - vb[1]) < 0.3) {
        mapView.cx = (nx + vb[2] / 2 - b[0]) / b[2];
        mapView.cy = (ny + vb[3] / 2 - b[1]) / b[3];
        return;
      }
      var fromX = vb[0], fromY = vb[1], t0 = (window.performance || Date).now();
      function step(t) {
        var p = Math.min(1, ((window.performance || Date).now() - t0) / 180);
        var e = 1 - Math.pow(1 - p, 3);
        var cx = fromX + (nx - fromX) * e, cy = fromY + (ny - fromY) * e;
        svgEl.setAttribute("viewBox", [cx, cy, vb[2], vb[3]].map(function (v) { return v.toFixed(1); }).join(" "));
        if (p < 1) { requestAnimationFrame(step); return; }
        mapView.cx = (nx + vb[2] / 2 - b[0]) / b[2];
        mapView.cy = (ny + vb[3] / 2 - b[1]) / b[3];
      }
      requestAnimationFrame(step);
    }
    svg.addEventListener("pointerdown", function (e) {
      if (e.pointerType === "mouse" && e.button !== 0) return;
      var vb = (svg.getAttribute("viewBox") || "0 0 1000 626").split(/\s+/).map(Number);
      drag = { x: e.clientX, y: e.clientY, vb: vb, moved: 0 };
      mapDragMoved = false;
      svg.classList.add("dragging");
      // 不用 setPointerCapture：捕获会把后续 click 重定向到 <svg>，点位就点不开了
      window.addEventListener("pointermove", onPointerMove, { passive: false });
      window.addEventListener("pointerup", onPointerUp);
      window.addEventListener("pointercancel", onPointerUp);
    });
    svg.addEventListener("wheel", function (e) {
      if (!e.deltaY) return;
      e.preventDefault();
      mapView.k = Math.min(6, Math.max(1, mapView.k * (e.deltaY < 0 ? 1.15 : 1 / 1.15)));
      applyMapView();
      scheduleRelabel();
    }, { passive: false });
  }

  /* ── 筛选与表格 ───────────────────────────────────────────────────── */
  function buildFilters() {
    var st = $("#f-state"), seen = {};
    INTEL.supplier_links.forEach(function (r) {
      if (r.state && r.state !== "未披露" && !seen[r.state]) { seen[r.state] = 1; }
    });
    Object.keys(seen).sort().forEach(function (v) {
      st.insertAdjacentHTML("beforeend", '<option value="' + esc(v) + '">' + esc(v) + " · " + esc(STATE_NAMES[v] || v) + "</option>");
    });
    var proc = $("#f-process"), procs = {};
    INTEL.supplier_links.forEach(function (r) {
      Object.keys(cap(r).processes || {}).forEach(function (k) { procs[k] = 1; });
    });
    Object.keys(procs).sort().forEach(function (k) {
      proc.insertAdjacentHTML("beforeend", '<option value="' + esc(k) + '">' + esc(PROC_CN[k] || k) + "</option>");
    });
    $$(".sc-cat button").forEach(function (b) {
      b.addEventListener("click", function () {
        STATE.cat = b.getAttribute("data-cat");
        $$(".sc-cat button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        renderTable();
      });
    });
    $("#f-state").addEventListener("change", function (e) { STATE.state = e.target.value; renderTable(); });
    $("#f-evidence").addEventListener("change", function (e) { STATE.evidence = e.target.value; renderTable(); });
    $("#f-process").addEventListener("change", function (e) { STATE.process = e.target.value; renderTable(); });
    $("#f-watch").addEventListener("change", function (e) { STATE.watchOnly = e.target.checked; renderTable(); });
    $("#f-q").addEventListener("input", function (e) { STATE.q = e.target.value.trim().toLowerCase(); renderTable(); });
    $("#sc-reset").addEventListener("click", function () {
      STATE = { cat: "all", state: "all", evidence: "all", process: "all", watchOnly: false, q: "" };
      $("#f-state").value = "all"; $("#f-evidence").value = "all"; $("#f-process").value = "all";
      $("#f-watch").checked = false; $("#f-q").value = "";
      $$(".sc-cat button").forEach(function (x) { x.setAttribute("aria-pressed", x.getAttribute("data-cat") === "all" ? "true" : "false"); });
      renderTable();
    });
    $("#sc-export").addEventListener("click", exportCSV);
  }

  function filtered() {
    return INTEL.supplier_links.filter(function (r) {
      if (isHidden(r.id)) return false;   // 已转入跟进台账 / 已从清单删除
      if (STATE.cat !== "all" && r.vendor_category !== STATE.cat) return false;
      if (STATE.state !== "all" && r.state !== STATE.state) return false;
      if (STATE.evidence !== "all") {
        var ok = STATE.evidence === "watch" ? !!r.watchlist
          : (r.evidence_level === STATE.evidence && !r.watchlist);
        if (!ok) return false;
      }
      if (STATE.process !== "all") {
        if (!(cap(r).processes || {})[STATE.process]) return false;
      }
      if (STATE.watchOnly && !r.watchlist) return false;
      if (STATE.q) {
        var hay = [r.name, r.summary, r.role, r.industries, r.certs, r.bhs_customers, r.city, r.state].join(" ").toLowerCase();
        if (hay.indexOf(STATE.q) < 0) return false;
      }
      return true;
    }).sort(function (a, b) {
      // 短名单优先：观察名单只在「只看观察名单」或单独筛选时才会靠前
      var wa = a.watchlist ? 1 : 0, wb = b.watchlist ? 1 : 0;
      return (wa - wb) || (scoreTotal(b) - scoreTotal(a)) || a.name.localeCompare(b.name);
    });
  }

  function renderTable() {
    var rows = filtered(), body = $("#sc-body"), cnt = $("#sc-count");
    var total = INTEL.supplier_links.length;
    var inList = total - DELETED.length - TRACK.length;
    if (cnt) {
      var extra = [];
      if (TRACK.length) extra.push("跟进台账 " + TRACK.length + " 家");
      if (DELETED.length) extra.push("已删除 " + DELETED.length + " 家");
      cnt.innerHTML = "显示 <b>" + rows.length + "</b> / " + inList + " 家" +
        (extra.length ? "（不在清单：<b>" + extra.join(" · ") + "</b>）" : "") +
        " · 短名单优先，同组内按两道门槛总分排序（A：垂直度 + 工序；B：live airport + BHS 实绩）";
    }
    $$("[data-kpi-total]").forEach(function (el) { el.textContent = total; });
    if (!rows.length) {
      body.innerHTML = '<tr><td colspan="9" class="sc-empty">没有符合条件的供应商，试试放宽筛选</td></tr>';
      return;
    }
    body.innerHTML = rows.map(function (r) {
      var c = cap(r);
      var procs = Object.keys(c.processes || {}).slice(0, 4).map(function (k) {
        var v = c.processes[k];
        var tag = v === "inhouse" ? "自有" : (v && String(v).indexOf("outsourced") === 0 ? "外协" : "");
        return '<span class="tag">' + esc(PROC_CN[k] || k) + (tag ? " · " + tag : "") + "</span>";
      }).join("");
      return '<tr data-id="' + esc(r.id) + '"' + (r.watchlist ? ' class="is-watch"' : "") + ">" +
        '<td class="c-name">' + esc(r.name) + "<small>" + esc(dash(r.bhs_customers)).slice(0, 56) + "</small></td>" +
        "<td>" + catBadge(r.vendor_category) + "</td>" +
        '<td class="c-mono">' + esc(loc(r)) + "</td>" +
        "<td>" + (procs || '<span class="tag">见详情</span>') + "</td>" +
        '<td class="c-score">' + num(r.score_vertical) + " <i>/5</i></td>" +
        '<td class="c-score">' + num(r.score_process) + " <i>/5</i></td>" +
        "<td>" + evidenceBadge(r) + "</td>" +
        '<td class="c-mono">' + dash(r.last_checked) + "</td>" +
        '<td class="c-op"><button class="row-del" type="button" data-del-id="' + esc(r.id) + '" title="从清单删除">×</button></td>' + "</tr>";
    }).join("");
    $$("tr[data-id]", body).forEach(function (tr) {
      tr.addEventListener("click", function () {
        var rec = INTEL.supplier_links.filter(function (x) { return x.id === tr.getAttribute("data-id"); })[0];
        if (rec) openDialog(rec);
      });
    });
    $$("[data-del-id]", body).forEach(function (b) {
      b.addEventListener("click", function (e) {
        e.stopPropagation();
        deleteSupplier(b.getAttribute("data-del-id"));
      });
    });
  }

  /* ── 详情弹窗 ─────────────────────────────────────────────────────── */
  function srcById(id) {
    if (!SRC_INDEX[id]) SRC_INDEX[id] = INTEL.sources.filter(function (s) { return s.id === id; })[0];
    return SRC_INDEX[id];
  }
  function capGrid(c) {
    if (!c || !Object.keys(c).length) return '<p class="sub">未披露</p>';
    var items = [];
    function add(label, v, suffix) {
      if (v === null || v === undefined || v === "" || v === "未披露") return;
      if (Array.isArray(v)) v = v.length ? v.join(" / ") : "";
      if (v === "") return;
      items.push('<div class="cap-item"><span>' + esc(label) + "</span><b>" + esc(v) + (suffix || "") + "</b></div>");
    }
    add("激光功率", c.laser_power_kw, " kW");
    add("碳钢切割上限", c.laser_max_carbon_mm, " mm");
    add("不锈钢切割上限", c.laser_max_ss_mm, " mm");
    add("折弯吨位", c.press_tonnage, " T");
    add("折弯台面", c.press_bed_ft, " ft");
    add("焊接工艺", c.welding);
    add("拉丝", c.brushing);
    add("喷塑", c.powder_coating);
    add("膜厚检测", c.film_thickness_gauge === true ? "有" : (c.film_thickness_gauge === false ? "无" : ""));
    add("服务区域", c.service_area);
    add("机场项目数", c.bhs_projects);
    add("live airport", c.live_airport === true ? "有" : (c.live_airport === false ? "无" : ""));
    add("OSHA 30 持证", c.osha30_count, " 人");
    add("EMR", c.emr);
    add("工会状态", c.union_status);
    add("州执照", c.licenses);
    add("保额", c.bonding_capacity_usd ? "US$" + Number(c.bonding_capacity_usd).toLocaleString() : "");
    add("夜间施工", c.night_work === true ? "可" : (c.night_work === false ? "否" : ""));
    if (!items.length) return '<p class="sub">未披露</p>';
    // 按条数排布列宽：≤5 条一行铺满；更多时按行均分，避免最后一行只剩一两张、右侧留白
    var K = items.length <= 5 ? items.length : Math.ceil(items.length / Math.ceil(items.length / 5));
    var basis = (100 / K).toFixed(4), gapFix = (8 * (K - 1) / K).toFixed(3);
    var style = ' style="flex:1 1 calc(' + basis + '% - ' + gapFix + 'px)"';
    return '<div class="cap-grid">' + items.join("").replace(/<div class="cap-item">/g, '<div class="cap-item"' + style + ">") + "</div>";
  }
  function airportList(c) {
    var arr = c.airport_projects || [];
    if (!arr.length) return '<p class="sub">未披露具体机场项目（见上栏客户线索）</p>';
    return '<ul class="src-list">' + arr.map(function (p) {
      return "<li><b>" + esc(p.airport || "未披露") + "</b>" +
        (p.year ? ' <span class="src-meta">' + esc(p.year) + "</span>" : "") +
        '<br><span class="src-meta">' + esc(p.scope || "") +
        (p.amount && p.amount !== "未披露" ? " · " + esc(p.amount) : "") + "</span></li>";
    }).join("") + "</ul>";
  }
  function openDialog(r, ctx) {
    if (!r) return;
    var c = cap(r);
    $("#detail-kind").textContent = (CAT[r.vendor_category] || "") + " · " + r.id;
    var srcs = (r.source_ids || []).map(srcById).filter(Boolean);
    var html = [];
    var group = ctx && ctx.group ? ctx.group : null;
    if (group && group.length > 1) {
      html.push('<div class="dlg-tabs" role="tablist" aria-label="同城供应商">' + group.map(function (g) {
        var on = g.id === r.id;
        return '<button type="button" role="tab" class="dlg-tab' + (on ? " on" : "") + '" data-id="' + esc(g.id) +
          '" aria-selected="' + (on ? "true" : "false") + '"><span class="dlg-tab-name">' + esc(g.name) + "</span>" +
          '<span class="dlg-tab-meta">' + esc(CAT[g.vendor_category] || "") +
          (g.state && g.state !== "未披露" ? " · " + esc(g.state) : "") +
          (g.watchlist ? " · 观察" : "") + "</span></button>";
      }).join("") + '<span class="dlg-tabs-note">同一城市 ' + group.length + ' 家</span></div>');
    }
    html.push('<div class="dlg-title"><h3>' + esc(r.name) + "</h3>" + catBadge(r.vendor_category) + evidenceBadge(r) + "</div>");
    html.push('<div class="dlg-meta"><span>总部：' + esc(loc(r)) + "</span>" +
      (r.address ? '<span>地址：' + esc(r.address) + "</span>" : "") + "<span>成立：" + num(r.founded_year) +
      "</span><span>员工：" + num(r.employees) + "</span><span>厂房：" +
      (r.facility_sqft ? Number(r.facility_sqft).toLocaleString() + " sq ft" : "未披露") + "</span></div>");
    var lab = r.vendor_category === "installer"
      ? ["live airport 经验", "BHS 实绩"] : ["行业垂直度", "工序完整度"];
    html.push('<div class="scores"><div class="score-pill"><b>' + num(r.score_vertical) + "</b><span>" + lab[0] + "</span></div>" +
      '<div class="score-pill"><b>' + num(r.score_process) + "</b><span>" + lab[1] + "</span></div></div>");
    html.push('<div class="dlg-sec"><h4>五段式信息卡</h4><dl class="info5">');
    html.push("<dt>业主 / 客户</dt><dd>" + esc(dash(r.bhs_customers)) + "</dd>");
    html.push("<dt>供应商 / 承包方</dt><dd><b>" + esc(r.name) + "</b> — " + esc(dash(r.role)) + "</dd>");
    html.push("<dt>项目状况</dt><dd>" + esc(dash(r.industries)) + (c.service_area ? " · 服务区域：" + esc(c.service_area) : "") + "</dd>");
    html.push("<dt>招标 / 合同</dt><dd>" + esc(dash(r.certs)) +
      (c.bonding_capacity_usd ? " · 保额 US$" + Number(c.bonding_capacity_usd).toLocaleString() : "") +
      (c.union_status && c.union_status !== "未披露" ? " · " + esc(c.union_status) : "") + "</dd>");
    html.push("<dt>金额与来源</dt><dd>寻源阶段无授标金额；来源 " + srcs.length + " 条，见下</dd></dl></div>");
    html.push('<div class="dlg-sec"><h4>能力画像</h4>' + capGrid(c) + "</div>");
    if (r.vendor_category === "installer") html.push('<div class="dlg-sec"><h4>机场实绩</h4>' + airportList(c) + "</div>");
    html.push('<div class="dlg-sec"><h4>一句话说明</h4><p>' + esc(dash(r.summary)) + "</p></div>");
    if (r.todo && r.todo !== "未披露") html.push('<div class="dlg-sec"><h4>待补证 / 下一步</h4><p>' + esc(r.todo) + "</p></div>");
    if (r.watchlist) html.push('<div class="dlg-sec"><h4>观察名单</h4><p><b>出局原因：</b>' + esc(dash(r.reject_reason)) +
      "<br><b>复活条件：</b>" + esc(dash(r.revive_condition)) + "</p></div>");
    html.push('<div class="dlg-sec"><h4>专员操作</h4>' + followBox(r) + "</div>");
    html.push('<div class="dlg-sec"><h4>来源台账（' + srcs.length + "）</h4><ul class=\"src-list\">" +
      srcs.map(function (s) {
        return '<li><a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.title || s.url) + "</a>" +
          '<span class="src-meta">' + esc(s.id) + " · " + esc(s.grade) + " 级 · " + esc(s.publisher || "") +
          (s.access_status !== "ok" ? " · " + esc(s.access_status) : "") + "</span>" +
          (s.note && s.note !== "未披露" ? '<br><span class="src-meta">' + esc(s.note) + "</span>" : "") + "</li>";
      }).join("") + "</ul></div>");
    var body = $("#dialog-body");
    body.innerHTML = html.join("");
    if (group && group.length > 1) {
      $$(".dlg-tab", body).forEach(function (b) {
        b.addEventListener("click", function () {
          var rec = byId(b.getAttribute("data-id"));
          if (rec && rec.id !== r.id) openDialog(rec, ctx);
        });
      });
    }
    body.scrollTop = 0;
    bindFollow(r.id);
    var dlg = $("#detail-dialog");
    if (dlg.showModal) { if (!dlg.open) dlg.showModal(); } else if (!dlg.hasAttribute("open")) dlg.setAttribute("open", "");
  }

  /* ── 跟进台账 ─────────────────────────────────────────────────────── */
  function startTrack(id) {
    var r = byId(id);
    if (!r) return;
    if (findTrack(id)) { gotoRow(id); return; }
    TRACK.push({
      id: id, name: r.name, cat: r.vendor_category, status: "S0", statusDate: todayStr(),
      evidence: "", gap: "", next: "", quote: "", owner: "", target: "", note: "", startedAt: todayStr()
    });
    saveTrack(); renderTrack(); renderTable(); goToRowDelay(id);
  }
  function goToRowDelay(id) { setTimeout(function () { gotoRow(id); }, 60); }
  function gotoRow(id) {
    var sec = $("#track");
    if (sec) sec.scrollIntoView({ behavior: "smooth", block: "start" });
    setTimeout(function () {
      var tr = document.querySelector('#tr-body tr[data-tid="' + id + '"]');
      if (!tr) return;
      tr.classList.add("tr-flash");
      setTimeout(function () { tr.classList.remove("tr-flash"); }, 1800);
    }, 260);
  }
  function followBox(r) {
    var t = findTrack(r.id);
    if (!t) {
      return '<div class="follow-box"><button class="btn-follow" type="button" id="dlg-follow">开始跟进</button>' +
        '<span class="follow-meta">点一下，本条转入「跟进台账」：保留供应商名称与品类，其余九个维度由专员填写。</span></div>';
    }
    return '<div class="follow-box"><span class="badge ' + stageBadge(t.status) + '">' + esc(stageLabel(t.status)) + "</span>" +
      '<span class="follow-meta">已在跟进 · 状态更新日 ' + esc(t.statusDate || "—") +
      (t.owner ? " · 负责人 " + esc(t.owner) : "") + '</span>' +
      '<button class="btn-follow ghost" type="button" id="dlg-goto-track">打开跟进台账</button></div>';
  }
  function bindFollow(id) {
    var b = $("#dlg-follow"), g = $("#dlg-goto-track");
    if (b) b.addEventListener("click", function () {
      startTrack(id);
      var d = $("#detail-dialog"); if (d && d.close) d.close();
    });
    if (g) g.addEventListener("click", function () {
      var d = $("#detail-dialog"); if (d && d.close) d.close();
      gotoRow(id);
    });
  }
  function renderTrack() {
    var body = $("#tr-body"); if (!body) return;
    var cnt = $("#tr-count");
    if (cnt) cnt.innerHTML = TRACK.length
      ? "已跟进 <b>" + TRACK.length + "</b> 家 · 候选池共 " + INTEL.supplier_links.length + " 家"
      : "尚未开始跟进 · 候选池共 " + INTEL.supplier_links.length + " 家";
    var w = $("#tr-warn"); if (w) w.hidden = STORE_OK;
    if (!TRACK.length) {
      body.innerHTML = '<tr><td colspan="12" class="tr-empty">还没有跟进记录。打开任一供应商详情，点「开始跟进」，这条就会转到本表。</td></tr>';
      return;
    }
    body.innerHTML = TRACK.map(function (t) {
      return '<tr data-tid="' + esc(t.id) + '">' +
        '<td class="tr-name"><b>' + esc(t.name) + '</b><span class="tr-id">' + esc(t.id) + "</span></td>" +
        "<td>" + catBadge(t.cat) + "</td>" +
        '<td><select class="tr-sel st-' + esc(t.status) + '" data-f="status">' +
          STAGES.map(function (s) { return '<option value="' + s[0] + '"' + (s[0] === t.status ? " selected" : "") + ">" + s[0] + " " + s[1] + "</option>"; }).join("") +
        "</select></td>" +
        '<td class="tr-date" data-f="statusDate">' + esc(t.statusDate || "—") + "</td>" +
        ["evidence", "gap", "next", "quote", "owner"].map(function (k) {
          var label = "";
          TRACK_FIELDS.forEach(function (f) { if (f[0] === k) label = f[1]; });
          return "<td><textarea class=\"tr-in\" rows=\"1\" data-f=\"" + k + "\" placeholder=\"" + label + "\">" + esc(t[k] || "") + "</textarea></td>";
        }).join("") +
        '<td><input class="tr-in tr-datein" type="date" data-f="target" value="' + esc(t.target || "") + '"></td>' +
        '<td><textarea class="tr-in" rows="1" data-f="note" placeholder="备注">' + esc(t.note || "") + "</textarea></td>" +
        '<td><button class="tr-del" type="button" data-del="' + esc(t.id) + '" title="移出跟进">×</button></td>' +
      "</tr>";
    }).join("");
    $$("#tr-body textarea").forEach(autoGrow);
  }
  function bindTrack() {
    var body = $("#tr-body"); if (!body) return;
    function touchRow(tr, rec, f) {
      if (f !== "statusDate") {
        rec.statusDate = todayStr();
        var d = tr.querySelector('[data-f="statusDate"]');
        if (d) d.textContent = rec.statusDate;
      }
      saveTrack();
    }
    body.addEventListener("change", function (e) {
      var el = e.target, tr = el.closest("tr"), f = el.getAttribute("data-f");
      if (!tr || !f) return;
      var rec = findTrack(tr.getAttribute("data-tid"));
      if (!rec) return;
      rec[f] = el.value;
      if (f === "status") el.className = "tr-sel st-" + el.value;
      touchRow(tr, rec, f);
    });
    body.addEventListener("input", function (e) {
      var el = e.target;
      if (el.tagName !== "TEXTAREA") return;
      autoGrow(el);
      var tr = el.closest("tr"), f = el.getAttribute("data-f");
      if (!tr || !f) return;
      var rec = findTrack(tr.getAttribute("data-tid"));
      if (!rec) return;
      rec[f] = el.value;
      touchRow(tr, rec, f);
      clearTimeout(saveTimer);
      saveTimer = setTimeout(saveTrack, 600);
    });
    body.addEventListener("click", function (e) {
      var b = e.target.closest("[data-del]");
      if (!b) return;
      var id = b.getAttribute("data-del"), rec = findTrack(id);
      if (!rec) return;
      askConfirm("移出跟进台账", "把「" + rec.name + "」移出跟进台账？移出后它会回到供应链清单，本行已填内容会被删除（10 秒内可撤回）。", "移出").then(function (ok) {
        if (!ok) return;
        var snapshot = JSON.parse(JSON.stringify(rec));
        TRACK = TRACK.filter(function (t) { return t.id !== id; });
        saveTrack(); renderTrack(); renderTable();
        toast("「" + rec.name + "」已移出跟进，回到供应链清单", function () {
          TRACK.push(snapshot); saveTrack(); renderTrack(); renderTable();
        });
      });
    });
  }

  /* ── RFQ（可编辑） ────────────────────────────────────────────────── */
  function defaultRFQ() {
    var g = { fabricator: [], installer: [] };
    (INTEL.rfq_items || []).forEach(function (r) {
      (g[r.vendor_category] || g.fabricator).push({ question: r.question || "", why: r.why || "", expected: r.expected || "" });
    });
    return g;
  }
  function loadRFQ() {
    var saved = storeGet(RFQ_KEY, null);
    RFQ = (saved && saved.fabricator && saved.installer) ? saved : defaultRFQ();
  }
  function saveRFQ() { storeSet(RFQ_KEY, RFQ); }

  /* ── RFQ ──────────────────────────────────────────────────────────── */
  function renderRFQ() {
    var host = $("#rfq-cols");
    if (!host) return;
    host.innerHTML = ["fabricator", "installer"].map(function (cat) {
      var items = RFQ[cat] || [];
      return '<div class="card rfq-card" data-cat="' + cat + '">' +
        '<div class="rfq-head"><h3>品类 ' + (cat === "fabricator" ? "A" : "B") + " · " + CAT[cat] + "</h3>" +
          '<span class="rfq-n">' + items.length + " 项</span></div>" +
        '<p class="sub rfq-tip">文字可直接点开修改；「＋ 添加节点」可无限追加，「×」删除单条。改动自动存在本机浏览器。</p>' +
        '<ol class="rfq">' + items.map(function (q, i) {
          return '<li data-i="' + i + '">' +
            '<div class="rfq-q" contenteditable="true" data-f="question" spellcheck="false">' + esc(q.question || "") + "</div>" +
            '<div class="rfq-w"><span class="rfq-lbl">为什么问</span>' +
              '<span class="rfq-why" contenteditable="true" data-f="why" spellcheck="false">' + esc(q.why || "") + "</span></div>" +
            '<div class="rfq-w"><span class="rfq-lbl">期望</span>' +
              '<span class="rfq-why" contenteditable="true" data-f="expected" spellcheck="false">' + esc(q.expected || "") + "</span></div>" +
            '<button class="rfq-del" type="button" data-rfq-del="' + i + '" title="删除该节点">×</button>' +
          "</li>";
        }).join("") + "</ol>" +
        '<button class="rfq-add" type="button" data-rfq-add="' + cat + '">＋ 添加节点</button>' +
        '<button class="rfq-reset" type="button" data-rfq-reset="' + cat + '">恢复默认清单</button>' +
      "</div>";
    }).join("");
  }
  function bindRFQ() {
    var host = $("#rfq-cols"); if (!host) return;
    var t = null;
    host.addEventListener("input", function (e) {
      var el = e.target, li = el.closest("li[data-i]");
      if (!li || !el.getAttribute("data-f")) return;
      var cat = el.closest(".rfq-card").getAttribute("data-cat"), i = +li.getAttribute("data-i");
      if (!RFQ[cat] || !RFQ[cat][i]) return;
      RFQ[cat][i][el.getAttribute("data-f")] = el.innerText.replace(/\u00a0/g, " ").trim();
      clearTimeout(t); t = setTimeout(saveRFQ, 600);
    });
    host.addEventListener("click", function (e) {
      var add = e.target.closest("[data-rfq-add]");
      if (add) {
        var cat = add.getAttribute("data-rfq-add");
        RFQ[cat].push({ question: "新问询节点", why: "", expected: "" });
        saveRFQ(); renderRFQ();
        var card = host.querySelector('.rfq-card[data-cat="' + cat + '"]');
        var last = card && card.querySelector("li:last-child .rfq-q");
        if (last) { last.focus(); document.execCommand && document.execCommand("selectAll", false, null); }
        return;
      }
      var del = e.target.closest("[data-rfq-del]");
      if (del) {
        var c2 = del.closest(".rfq-card").getAttribute("data-cat"), i = +del.getAttribute("data-rfq-del");
        if (!window.confirm("删除这条问询节点？")) return;
        RFQ[c2].splice(i, 1); saveRFQ(); renderRFQ(); return;
      }
      var rst = e.target.closest("[data-rfq-reset]");
      if (rst) {
        var c3 = rst.getAttribute("data-rfq-reset");
        if (!window.confirm("把品类 " + (c3 === "fabricator" ? "A" : "B") + " 的清单恢复成默认问询项？自定义的节点会被清掉。")) return;
        var d = defaultRFQ(); RFQ[c3] = d[c3]; saveRFQ(); renderRFQ();
      }
    });
  }

  /* ── 跟进台账导出 .xlsx（前端直接写 OOXML，不依赖任何库） ──────────── */
  var CRC_TABLE = (function () {
    var t = new Array(256), c, n, k;
    for (n = 0; n < 256; n++) {
      c = n;
      for (k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
      t[n] = c >>> 0;
    }
    return t;
  })();
  function crc32(buf) {
    var c = 0xFFFFFFFF;
    for (var i = 0; i < buf.length; i++) c = CRC_TABLE[(c ^ buf[i]) & 0xFF] ^ (c >>> 8);
    return (c ^ 0xFFFFFFFF) >>> 0;
  }
  function zipStore(entries) {
    var enc = new TextEncoder(), parts = [], central = [], offset = 0;
    entries.forEach(function (e) {
      var name = enc.encode(e.name), data = e.data, crc = crc32(data);
      var lh = new Uint8Array(30 + name.length), dv = new DataView(lh.buffer);
      dv.setUint32(0, 0x04034b50, true); dv.setUint16(4, 20, true); dv.setUint16(6, 0x0800, true);
      dv.setUint16(8, 0, true); dv.setUint16(10, 0, true); dv.setUint16(12, 0x21, true);
      dv.setUint32(14, crc, true); dv.setUint32(18, data.length, true); dv.setUint32(22, data.length, true);
      dv.setUint16(26, name.length, true); dv.setUint16(28, 0, true);
      lh.set(name, 30);
      parts.push(lh, data);
      var ch = new Uint8Array(46 + name.length), cv = new DataView(ch.buffer);
      cv.setUint32(0, 0x02014b50, true); cv.setUint16(4, 20, true); cv.setUint16(6, 20, true);
      cv.setUint16(8, 0x0800, true); cv.setUint16(10, 0, true); cv.setUint16(12, 0, true); cv.setUint16(14, 0x21, true);
      cv.setUint32(16, crc, true); cv.setUint32(20, data.length, true); cv.setUint32(24, data.length, true);
      cv.setUint16(28, name.length, true); cv.setUint32(42, offset, true);
      ch.set(name, 46);
      central.push(ch);
      offset += lh.length + data.length;
    });
    var cdSize = central.reduce(function (s, c) { return s + c.length; }, 0);
    var eocd = new Uint8Array(22), ev = new DataView(eocd.buffer);
    ev.setUint32(0, 0x06054b50, true);
    ev.setUint16(8, entries.length, true); ev.setUint16(10, entries.length, true);
    ev.setUint32(12, cdSize, true); ev.setUint32(16, offset, true);
    var all = parts.concat(central, [eocd]);
    var total = all.reduce(function (s, x) { return s + x.length; }, 0);
    var out = new Uint8Array(total), pos = 0;
    all.forEach(function (x) { out.set(x, pos); pos += x.length; });
    return out;
  }
  function xesc(s) {
    return String(s === null || s === undefined ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function colName(i) {
    var s = "";
    i = i + 1;
    while (i > 0) { var m = (i - 1) % 26; s = String.fromCharCode(65 + m) + s; i = Math.floor((i - 1) / 26); }
    return s;
  }
  function sheetXml(head, rows) {
    var cols = [26, 14, 12, 13, 38, 34, 32, 18, 12, 13, 26];
    var out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
      '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><cols>'];
    cols.forEach(function (w, i) { out.push('<col min="' + (i + 1) + '" max="' + (i + 1) + '" width="' + w + '" customWidth="1"/>'); });
    out.push("</cols><sheetData>");
    function row(cells, r) {
      out.push('<row r="' + r + '">' + cells.map(function (v, i) {
        var s = String(v === null || v === undefined ? "" : v);
        if (s === "") return "";
        return '<c r="' + colName(i) + r + '" t="inlineStr"><is><t xml:space="preserve">' + xesc(s) + "</t></is></c>";
      }).join("") + "</row>");
    }
    row(head, 1);
    rows.forEach(function (cells, i) { row(cells, i + 2); });
    out.push("</sheetData></worksheet>");
    return out.join("");
  }
  function downloadXlsx(filename, head, rows) {
    var enc = new TextEncoder();
    var files = [{
      name: "[Content_Types].xml", data: enc.encode('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>')
    }, {
      name: "_rels/.rels", data: enc.encode('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    }, {
      name: "xl/workbook.xml", data: enc.encode('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="跟进台账" sheetId="1" r:id="rId1"/></sheets></workbook>')
    }, {
      name: "xl/_rels/workbook.xml.rels", data: enc.encode('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
    }, {
      name: "xl/worksheets/sheet1.xml", data: enc.encode(sheetXml(head, rows))
    }];
    var bytes = zipStore(files);
    var blob = new Blob([bytes], { type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  }
  function exportTrackXlsx() {
    if (!TRACK.length) { toast("跟进台账还是空的，先点「开始跟进」", null); return; }
    var head = ["供应商", "品类", "当前状态", "状态更新日", "已具备证据", "进下一状态的缺口",
      "下一步动作", "报价可采信度", "负责人", "目标日", "备注"];
    var rows = TRACK.map(function (t) {
      return [t.name, CAT[t.cat] || t.cat, stageLabel(t.status), t.statusDate || "",
        t.evidence || "", t.gap || "", t.next || "", t.quote || "", t.owner || "", t.target || "", t.note || ""];
    });
    downloadXlsx("跟进台账_" + todayStr() + ".xlsx", head, rows);
    toast("已导出 " + rows.length + " 条跟进记录", null);
  }

  /* ── 导出 ─────────────────────────────────────────────────────────── */
  function exportCSV() {
    var rows = filtered();
    var head = ["编号", "公司", "品类", "城市", "州", "证据", "垂直度", "工序分", "观察名单", "认证", "BHS 客户", "环节", "一句话", "来源数"];
    var lines = [head.join(",")];
    rows.forEach(function (r) {
      var cells = [r.id, r.name, CAT[r.vendor_category] || r.vendor_category, r.city, r.state, r.evidence_level,
        r.score_vertical, r.score_process, r.watchlist ? "是" : "否", r.certs, r.bhs_customers, r.role, r.summary,
        (r.source_ids || []).length];
      lines.push(cells.map(function (v) {
        return '"' + String(v === null || v === undefined ? "" : v).replace(/"/g, '""') + '"';
      }).join(","));
    });
    var blob = new Blob(["\ufeff" + lines.join("\r\n")], { type: "text/csv;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "北美BHS供应商寻源_" + (INTEL.asof || "") + ".csv";
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1500);
  }

  /* 单文件模式：直接从前端内存导出完整 JSON，不依赖 intel.json 文件 */
  function bindDownload() {
    var el = document.getElementById("dl-json");
    if (!el) return;
    el.addEventListener("click", function (e) {
      e.preventDefault();
      var blob = new Blob([JSON.stringify(INTEL, null, 1)], { type: "application/json;charset=utf-8" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "北美BHS供应商寻源_" + (INTEL.asof || "") + ".json";
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 1500);
    });
  }

  /* ── 启动 ─────────────────────────────────────────────────────────── */
  function boot() {
    load().then(function (res) {
      INTEL = res[0]; MAP = res[1];
      INTEL.sources.forEach(function (s) { SRC_INDEX[s.id] = s; });
      loadTrack(); loadDeleted();     // 必须先读台账/删除名单，列表要据此排除
      renderKPI(); renderMap(); bindMapControls(); buildFilters(); renderTable();
      renderTrack(); bindTrack();
      var exp = $("#tr-export");
      if (exp) exp.addEventListener("click", exportTrackXlsx);
      loadRFQ(); renderRFQ(); bindRFQ();
      bindDownload();
      var method = $("#method-text");
      if (method) method.textContent = INTEL.method || "";
      var close = $("#dialog-close");
      if (close) close.addEventListener("click", function () { $("#detail-dialog").close(); });
      var dlg = $("#detail-dialog");
      if (dlg) dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    }).catch(function (err) {
      console.error(err);
      var b = $("#sc-body");
      if (b) b.innerHTML = '<tr><td colspan="8" class="sc-empty">数据加载失败：' + esc(err.message) + "</td></tr>";
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
