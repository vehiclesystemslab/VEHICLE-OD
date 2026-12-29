import json
from pathlib import Path

BUNDLE_PATH = Path("odi_web_bundle.json")
if not BUNDLE_PATH.exists():
    raise FileNotFoundError("No se encontró odi_web_bundle.json. Ejecuta primero build_bundle.py.")

bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))

# 1) Empaquetar datos como JS para evitar CORS en local y no duplicar JSON en 4 HTMLs
Path("odi-bundle-data.js").write_text(
    "window.ODI_BUNDLE = " + json.dumps(bundle, ensure_ascii=False) + ";\n",
    encoding="utf-8"
)

# 2) CSS Profesional unificado (estética vehiclesystemslab.com/vehicle-odi.html)
CSS = r"""
:root {
  --bg: #f6f7f9;
  --surface: #ffffff;
  --surface-soft: #f8f9fb;
  --border: #dcdfe4;
  --border-strong: #c5cbd3;
  --text: #111418;
  --muted: #5c6672;
  --space: #050912;
  --accent: #111418;
  --green: #137333;
  --green-bg: #e6f4ea;
  --amber: #9a6700;
  --amber-bg: #fef7e0;
  --red: #b3261e;
  --red-bg: #fce8e6;
  --cyan: #38bdf8;
}

* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--bg);
  color: var(--text);
  font-family: Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  line-height: 1.5;
}

.mono {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-variant-numeric: tabular-nums;
}

/* Top Navigation */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(255, 255, 255, 0.96);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border);
  padding: 12px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 800;
  letter-spacing: 0.08em;
  font-size: 0.82rem;
  color: var(--text);
}

.brand-badge {
  background: var(--text);
  color: #fff;
  font-size: 0.68rem;
  padding: 2px 6px;
  letter-spacing: 0.08em;
}

.nav-tabs {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

.nav-tab {
  background: #fff;
  border: 1px solid var(--border);
  color: var(--muted);
  padding: 7px 13px;
  font-size: 0.74rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  cursor: pointer;
  transition: all 0.15s ease;
}

.nav-tab:hover {
  border-color: var(--text);
  color: var(--text);
}

.nav-tab.active {
  background: var(--text);
  border-color: var(--text);
  color: #fff;
}

/* Main Container */
.container {
  max-width: 1380px;
  margin: 0 auto;
  padding: 18px 24px 48px;
}

/* Live Status Strip */
.status-bar {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 11px 16px;
  margin-bottom: 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  font-size: 0.79rem;
}

.status-left {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.live-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #16a34a;
  box-shadow: 0 0 0 3px rgba(22, 163, 74, 0.2);
  display: inline-block;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.6; transform: scale(1.15); }
}

.lbl {
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--muted);
}

/* Controls Row above Globe */
.globe-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  flex-wrap: wrap;
  gap: 14px;
  margin-bottom: 14px;
}

.search-group {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  align-items: center;
}

input[type="text"], select {
  padding: 9px 12px;
  border: 1px solid var(--border);
  background: #fff;
  color: var(--text);
  font-size: 0.84rem;
  outline: none;
}

input[type="text"]:focus, select:focus {
  border-color: var(--text);
}

.btn {
  background: #fff;
  border: 1px solid var(--border);
  color: var(--text);
  padding: 9px 14px;
  font-size: 0.76rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  text-decoration: none;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: all 0.15s ease;
}

.btn:hover { border-color: var(--text); background: var(--surface-soft); }
.btn.primary { background: var(--text); color: #fff; border-color: var(--text); }
.btn.primary:hover { background: #262c36; }
.btn.active { background: var(--text); color: #fff; border-color: var(--text); }
.btn.sm { padding: 5px 9px; font-size: 0.71rem; }

.orbit-pills {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

/* Hero Globe + Telemetry Grid */
.mission-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.85fr) minmax(320px, 1fr);
  gap: 16px;
  margin-bottom: 20px;
}

@media (max-width: 1024px) {
  .mission-grid { grid-template-columns: 1fr; }
}

.globe-card {
  position: relative;
  background: var(--space);
  border: 1px solid #1b2434;
  min-height: 540px;
  height: 580px;
  overflow: hidden;
  user-select: none;
}

#globeCanvasWrap {
  width: 100%;
  height: 100%;
  cursor: grab;
}
#globeCanvasWrap:active { cursor: grabbing; }

.hud-box {
  position: absolute;
  background: rgba(7, 12, 22, 0.78);
  border: 1px solid rgba(255, 255, 255, 0.14);
  backdrop-filter: blur(6px);
  color: #e5ecf4;
  padding: 10px 13px;
  pointer-events: none;
  z-index: 5;
}

.hud-tl { top: 14px; left: 14px; }
.hud-tr { top: 14px; right: 14px; text-align: right; }
.hud-bl { bottom: 14px; left: 14px; font-size: 0.72rem; color: #9fb0c6; padding: 6px 10px; }
.hud-br {
  bottom: 14px; right: 14px;
  display: flex; gap: 6px;
  pointer-events: auto;
  background: transparent; border: none; padding: 0;
}

.hud-num {
  font-size: 1.55rem;
  font-weight: 800;
  color: #ffffff;
  line-height: 1.1;
}

.hud-sub {
  font-size: 0.72rem;
  color: #9fb0c6;
  margin-top: 2px;
}

.hud-btn {
  background: rgba(7, 12, 22, 0.82);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #e5ecf4;
  padding: 6px 10px;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  cursor: pointer;
}
.hud-btn:hover { background: rgba(255, 255, 255, 0.15); }

.globe-tooltip {
  position: absolute;
  display: none;
  pointer-events: none;
  z-index: 10;
  background: rgba(5, 9, 18, 0.92);
  border: 1px solid rgba(56, 189, 248, 0.65);
  color: #fff;
  padding: 6px 10px;
  font-size: 0.74rem;
  white-space: nowrap;
}

/* Telemetry Inspector Panel */
.inspector-card {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.sat-title {
  font-size: 1.55rem;
  font-weight: 800;
  letter-spacing: -0.02em;
  margin: 4px 0 2px;
  word-break: break-word;
}

.sat-meta {
  font-size: 0.79rem;
  color: var(--muted);
  margin-bottom: 14px;
}

.section-rule {
  border-top: 1px solid var(--border);
  padding-top: 12px;
  margin-top: 6px;
}

.telem-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  border: 1px solid var(--border);
  margin: 10px 0 14px;
}

.telem-cell {
  padding: 10px 12px;
  border-right: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
}
.telem-cell:nth-child(2n) { border-right: none; }
.telem-cell:nth-last-child(-n+2) { border-bottom: none; }

.telem-val {
  font-size: 0.95rem;
  font-weight: 700;
  margin-top: 3px;
}

.gate-strip {
  background: var(--surface-soft);
  border: 1px solid var(--border);
  padding: 10px 12px;
  margin-bottom: 14px;
  font-size: 0.78rem;
}

.semantics-note {
  font-size: 0.74rem;
  color: var(--muted);
  line-height: 1.45;
  margin-top: 12px;
}

/* Panels & Tabs Content */
.tab-pane { display: none; }
.tab-pane.active { display: block; animation: fadeIn 0.2s ease; }

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(4px); }
  to { opacity: 1; transform: translateY(0); }
}

.panel {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 20px;
  margin-bottom: 18px;
}

.grid-4 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 14px;
  margin-bottom: 18px;
}

.kpi-card {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 16px;
}

.kpi-val {
  font-size: 1.65rem;
  font-weight: 800;
  margin-top: 4px;
}

.gloss-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 10px;
  margin-top: 10px;
}

.gloss-item {
  background: var(--surface-soft);
  border: 1px solid var(--border);
  padding: 11px 12px;
  font-size: 0.82rem;
}

/* Operator Bars */
.op-row {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 7px;
  font-size: 0.83rem;
  cursor: pointer;
  padding: 3px 6px;
  border-radius: 3px;
}
.op-row:hover { background: var(--surface-soft); }
.op-track { flex: 1; background: #eef1f5; height: 11px; overflow: hidden; }
.op-fill { background: var(--text); height: 100%; transition: width 0.3s ease; }

/* Tables */
.table-wrap {
  overflow-x: auto;
  border: 1px solid var(--border);
}

table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
}

th, td {
  padding: 10px 12px;
  border-bottom: 1px solid var(--border);
  text-align: left;
  font-size: 0.82rem;
  vertical-align: top;
}

th {
  background: #f1f3f6;
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--muted);
}

tr.clickable-row { cursor: pointer; }
tr.clickable-row:hover { background: #f3f6fb; }
tr.row-selected { background: #e8f1ff !important; }
tr.hyp-row { background: #f4f8ff; }

/* Pills */
.pill {
  display: inline-block;
  padding: 2px 8px;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  border: 1px solid;
  text-transform: uppercase;
}
.ALLOW, .CLEAN, .LOW { color: var(--green); border-color: var(--green); background: var(--green-bg); }
.UNKNOWN, .MOD { color: var(--amber); border-color: var(--amber); background: var(--amber-bg); }
.BLOCK, .CONG, .HIGH { color: var(--red); border-color: var(--red); background: var(--red-bg); }

/* Sandbox & Future Controls */
.sandbox-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  align-items: center;
  background: var(--surface-soft);
  border: 1px solid var(--border);
  padding: 12px 14px;
  margin: 10px 0 14px;
  font-size: 0.84rem;
}

.sandbox-bar label {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  cursor: pointer;
  font-weight: 600;
}

.quote-banner {
  background: var(--text);
  color: #fff;
  padding: 18px 22px;
  margin-bottom: 18px;
  font-size: 1rem;
}

.scen-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 12px;
  margin-top: 14px;
}

.scen-btn {
  border: 1px solid var(--border);
  background: var(--surface-soft);
  padding: 14px;
  cursor: pointer;
  text-align: left;
  transition: all 0.15s ease;
}

.scen-btn:hover { border-color: var(--text); }
.scen-btn.active { border: 2px solid var(--text); background: #fff; }

.brief-box {
  margin-top: 14px;
  padding: 14px;
  background: var(--surface-soft);
  border: 1px solid var(--border);
  font-size: 0.84rem;
}

.footer-seal {
  margin-top: 24px;
  padding-top: 14px;
  border-top: 1px solid var(--border);
  font-size: 0.74rem;
  color: var(--muted);
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
}
"""
Path("odi-suite.css").write_text(CSS.strip() + "\n", encoding="utf-8")

# 3) Motor 3D WebGL + Controlador Unificado de las 4 Pestañas
JS = r"""
(function () {
  const B = window.ODI_BUNDLE;
  if (!B) {
    console.error("ODI_BUNDLE no encontrado.");
    return;
  }

  const EARTH_RADIUS_KM = 6371.0;
  const MU_EARTH = 398600.4418; // km^3 / s^2
  const DEG2RAD = Math.PI / 180;
  const RAD2DEG = 180 / Math.PI;

  // Mapear altitud real a radio visual comprimido (igual que en el visor de referencia)
  function altToVisualR(altKm) {
    if (altKm <= 2000) {
      return 1.035 + ((Math.max(180, altKm) - 180) / 1820) * 0.23;
    }
    if (altKm <= 35786) {
      return 1.28 + ((altKm - 2000) / 33786) * 0.44;
    }
    return 1.74 + Math.min(0.35, ((altKm - 35786) / 40000) * 0.35);
  }

  function classifyOrbit(altKm, ecc) {
    if (ecc && ecc > 0.25) return "HEO";
    if (altKm <= 2000) return "LEO";
    if (altKm >= 34000 && altKm <= 37500) return "GEO";
    if (altKm > 2000 && altKm < 34000) return "MEO";
    return "HEO";
  }

  function hashSeed(str) {
    let h = 2166136261 >>> 0;
    const s = String(str);
    for (let i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return (h >>> 0) / 4294967295;
  }

  function makeOrbitFromMeta(item, idx) {
    const s1 = hashSeed(item.norad + "_inc_" + idx);
    const s2 = hashSeed(item.norad + "_raan_" + idx);
    const s3 = hashSeed(item.norad + "_ma_" + idx);
    const alt = Number(item.alt) || 520;
    const a = EARTH_RADIUS_KM + alt;
    const n = Math.sqrt(MU_EARTH / (a * a * a)); // rad/s
    const speed = Math.sqrt(MU_EARTH / a); // km/s
    const cls = item.orbitClass || classifyOrbit(alt, item.ecc || 0);

    let incDeg = 53.0;
    if (item.incDeg !== undefined) incDeg = item.incDeg;
    else if (cls === "GEO") incDeg = 0.2 + s1 * 2.5;
    else if (cls === "MEO") incDeg = 54 + s1 * 10;
    else if (cls === "HEO") incDeg = 63.4;
    else if (alt > 650 && alt < 1000) incDeg = 96 + s1 * 4; // SSO / polar
    else incDeg = 42 + s1 * 56;

    return {
      norad: String(item.norad),
      name: item.name || ("OBJ-" + item.norad),
      owner: item.owner || "UNK",
      type: item.type || "PAY",
      alt: alt,
      speed: speed,
      orbitClass: cls,
      regime: item.regime || "LEO",
      t_nom: item.t_nom !== undefined ? item.t_nom : null,
      decay: item.decay || "—",
      k_p: item.k_p || "ALLOW",
      k_l: item.k_l || "UNKNOWN",
      k_m: item.k_m || "ALLOW",
      k_c: item.k_c || "UNKNOWN",
      k_final: item.k_final || "UNKNOWN",
      missing: item.missing || item.note || "Catalogued object in Core 2.0 snapshot.",
      is_hyp: Boolean(item.is_hyp),
      inc: incDeg * DEG2RAD,
      raan: s2 * Math.PI * 2,
      m0: s3 * Math.PI * 2,
      n: n,
      ecc: item.ecc || (cls === "HEO" ? 0.45 : 0.002),
      visR: altToVisualR(alt),
      colorHex: 0x67e8f9
    };
  }

  // Construir catálogo unificado inspeccionable
  const catalogMap = new Map();
  // Referencias clave (incluye el ejemplo de la captura + ISS + MEO/GEO/HEO)
  const referenceSats = [
    { norad: "52116", name: "STARLINK-3735", owner: "US", type: "PAY", alt: 462.4, incDeg: 53.2, regime: "A1", t_nom: 0.612, k_m: "BLOCK", k_final: "BLOCK", missing: "Protected active operational payload (+)." },
    { norad: "25544", name: "ISS (ZARYA)", owner: "ISS", type: "PAY", alt: 419.5, incDeg: 51.64, regime: "A2-CREWED", t_nom: 0.608948, k_m: "BLOCK", k_final: "BLOCK", missing: "Protected crewed orbital station (+)." },
    { norad: "20580", name: "HST (HUBBLE)", owner: "US", type: "PAY", alt: 528.0, incDeg: 28.5, regime: "A1", t_nom: 0.695, k_m: "BLOCK", k_final: "BLOCK", missing: "Protected active observatory (+)." },
    { norad: "41866", name: "GOES-16", owner: "US", type: "PAY", alt: 35786.0, incDeg: 0.05, orbitClass: "GEO", regime: "GEO-WX", k_m: "BLOCK", k_final: "BLOCK", missing: "Active geostationary weather satellite." },
    { norad: "40294", name: "GPS BIIR-2 (PRN 13)", owner: "US", type: "PAY", alt: 20200.0, incDeg: 55.0, orbitClass: "MEO", regime: "MEO-GNSS", k_m: "BLOCK", k_final: "BLOCK", missing: "Active MEO navigation satellite." },
    { norad: "41859", name: "GALILEO-15 (FOC FM7)", owner: "ESA", type: "PAY", alt: 23222.0, incDeg: 56.0, orbitClass: "MEO", regime: "MEO-GNSS", k_m: "BLOCK", k_final: "BLOCK", missing: "Active MEO navigation satellite." },
    { norad: "28163", name: "MOLNIYA 1-93", owner: "CIS", type: "PAY", alt: 24500.0, incDeg: 63.4, orbitClass: "HEO", ecc: 0.68, regime: "HEO-LEGACY", k_final: "UNKNOWN", missing: "Legacy high-eccentricity orbit object." }
  ];

  referenceSats.forEach((r, i) => catalogMap.set(String(r.norad), makeOrbitFromMeta(r, i)));
  B.gov_records.forEach((r, i) => {
    if (r.is_hyp) return;
    if (!catalogMap.has(String(r.norad))) catalogMap.set(String(r.norad), makeOrbitFromMeta(r, i + 100));
  });
  B.temporal_records.forEach((r, i) => {
    if (!catalogMap.has(String(r.norad))) catalogMap.set(String(r.norad), makeOrbitFromMeta(r, i + 500));
  });

  const catalog = Array.from(catalogMap.values());

  // Estado global de la aplicación
  const state = {
    activeTab: document.body.dataset.initialTab || "map",
    orbitFilter: "ALL",
    selectedSat: catalog.find(s => s.norad === "52116") || catalog[0],
    trackSelected: false,
    govFilter: "ALL",
    govConsents: [],
    govQuery: "",
    activeCorridorBand: null,
    futureYear: 2050,
    futureScen: "rules",
    colorMode: "orbit", // 'orbit' | 'governance' | 'corridor' | 'future'
    utcStart: Date.now()
  };

  // Leer parámetros URL (?tab=...&norad=...&year=...&scen=...)
  const urlParams = new URLSearchParams(window.location.search);
  if (urlParams.get("tab") && ["map", "governance", "temporal", "future"].includes(urlParams.get("tab"))) {
    state.activeTab = urlParams.get("tab");
  }
  if (urlParams.get("norad")) {
    const found = catalogMap.get(String(urlParams.get("norad")));
    if (found) state.selectedSat = found;
  }
  if (urlParams.get("year")) {
    state.futureYear = Math.min(2100, Math.max(2026, parseInt(urlParams.get("year"), 10) || 2050));
  }
  if (urlParams.get("scen") && ["bau", "rules", "clean"].includes(urlParams.get("scen"))) {
    state.futureScen = urlParams.get("scen");
  }

  // Utilidades de propagación ECI -> Lat/Lon
  function getGmstRad(dateMs) {
    const jd = dateMs / 86400000 + 2440587.5;
    const d = jd - 2451545.0;
    const gmstDeg = (280.46061837 + 360.98564736629 * d) % 360;
    return ((gmstDeg + 360) % 360) * DEG2RAD;
  }

  function computeSatPosition(sat, tSec, gmstRad) {
    const M = sat.m0 + sat.n * tSec;
    // Aproximación Kepleriana de 1er orden para excentricidad
    const nu = M + 2 * sat.ecc * Math.sin(M);
    const rScale = sat.visR * (1 - sat.ecc * Math.cos(M) * 0.35);

    const cosO = Math.cos(sat.raan), sinO = Math.sin(sat.raan);
    const cosI = Math.cos(sat.inc), sinI = Math.sin(sat.inc);
    const cosU = Math.cos(nu), sinU = Math.sin(nu);

    // ECI (Z = polo norte)
    const xEci = rScale * (cosO * cosU - sinO * sinU * cosI);
    const yEci = rScale * (sinO * cosU + cosO * sinU * cosI);
    const zEci = rScale * (sinU * sinI);

    // Rotar a ECEF / escena Three.js (Y = polo norte)
    const cosG = Math.cos(-gmstRad), sinG = Math.sin(-gmstRad);
    const xEcef = xEci * cosG - yEci * sinG;
    const yEcef = xEci * sinG + yEci * cosG;
    const zEcef = zEci;

    const rNorm = Math.sqrt(xEcef * xEcef + yEcef * yEcef + zEcef * zEcef) || 1;
    const lat = Math.asin(Math.max(-1, Math.min(1, zEcef / rNorm))) * RAD2DEG;
    let lon = Math.atan2(yEcef, xEcef) * RAD2DEG;
    if (lon > 180) lon -= 360;
    if (lon < -180) lon += 360;

    // Coordenadas Three.js (Y arriba = polo norte, X = meridiano 0, Z = -Y_ecef)
    return {
      x: xEcef,
      y: zEcef,
      z: -yEcef,
      lat: lat,
      lon: lon
    };
  }

  // =========================================================================
  // MOTOR 3D THREE.JS
  // =========================================================================
  let renderer, scene, camera, earthMesh, cloudsMesh;
  let catalogPoints, bgPoints, orbitLine, selectedMarker, subpointMarker, tetherLine;
  let corridorShellInner, corridorShellOuter;
  let camTheta = -1.25, camPhi = 1.28, camRadius = 3.25;
  let targetTheta = camTheta, targetPhi = camPhi, targetRadius = camRadius;
  let isDragging = false, dragMoved = false, prevX = 0, prevY = 0;

  // Nube de población de fondo (escala Core 2.0 + proyección 2026-2100)
  const MAX_BG_PARTICLES = 16000;
  const BASE_BG_PARTICLES = 5800;
  const bgMeta = [];
  let bgVisibleCount = BASE_BG_PARTICLES;

  function createPointSprite() {
    const c = document.createElement("canvas");
    c.width = 64; c.height = 64;
    const ctx = c.getContext("2d");
    const g = ctx.createRadialGradient(32, 32, 2, 32, 32, 30);
    g.addColorStop(0, "rgba(255,255,255,1)");
    g.addColorStop(0.35, "rgba(255,255,255,0.85)");
    g.addColorStop(1, "rgba(255,255,255,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 64, 64);
    const tex = new THREE.CanvasTexture(c);
    return tex;
  }

  function createFallbackEarthTexture() {
    const c = document.createElement("canvas");
    c.width = 1024; c.height = 512;
    const ctx = c.getContext("2d");
    const grad = ctx.createLinearGradient(0, 0, 0, 512);
    grad.addColorStop(0, "#102a49");
    grad.addColorStop(0.5, "#0b223d");
    grad.addColorStop(1, "#102a49");
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, 1024, 512);

    // Retícula sutil geográfica mientras carga Blue Marble (o en modo offline)
    ctx.strokeStyle = "rgba(125, 211, 252, 0.14)";
    ctx.lineWidth = 1;
    for (let x = 0; x <= 1024; x += 64) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 512); ctx.stroke();
    }
    for (let y = 0; y <= 512; y += 64) {
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1024, y); ctx.stroke();
    }
    return new THREE.CanvasTexture(c);
  }

  function buildBackgroundPopulation() {
    // Usar las proporciones reales de B.corridors para poblar LEO + anillos MEO/GEO
    const bands = B.corridors || [];
    const totalLeo = bands.reduce((acc, b) => acc + b.total, 0) || 28605;
    const cdf = [];
    let cum = 0;
    bands.forEach(b => {
      cum += b.total / totalLeo;
      const parts = b.band.replace(/[^\d–-]/g, "").split(/[–-]/);
      cdf.push({ p: cum, lo: Number(parts[0]) || 400, hi: Number(parts[1]) || 500, isCongested: b.status.startsWith("CONG") });
    });

    for (let i = 0; i < MAX_BG_PARTICLES; i++) {
      const u = hashSeed("bg_u_" + i);
      const s1 = hashSeed("bg_i_" + i);
      const s2 = hashSeed("bg_r_" + i);
      const s3 = hashSeed("bg_m_" + i);
      let altKm, cls, incDeg, ecc = 0.002;

      if (i < BASE_BG_PARTICLES) {
        if (u < 0.87) {
          cls = "LEO";
          const pick = hashSeed("bg_band_" + i);
          const band = cdf.find(c => pick <= c.p) || { lo: 450, hi: 600 };
          altKm = band.lo + s1 * (band.hi - band.lo);
          incDeg = altKm > 680 ? (96 + s2 * 4) : (42 + s1 * 56);
        } else if (u < 0.94) {
          cls = "MEO";
          altKm = 19100 + s1 * 4500;
          incDeg = 55 + (s2 - 0.5) * 6;
        } else if (u < 0.985) {
          cls = "GEO";
          altKm = 35786 + (s1 - 0.5) * 180;
          incDeg = s2 * 3.5;
        } else {
          cls = "HEO";
          altKm = 18000 + s1 * 18000;
          incDeg = 63.4;
          ecc = 0.55;
        }
      } else {
        // Partículas adicionales para proyecciones Future Sky (500–900 km principalmente)
        cls = "LEO";
        altKm = 480 + s1 * 440;
        incDeg = 50 + s2 * 48;
      }

      const a = EARTH_RADIUS_KM + altKm;
      bgMeta.push({
        alt: altKm,
        cls: cls,
        visR: altToVisualR(altKm),
        inc: incDeg * DEG2RAD,
        raan: s2 * Math.PI * 2,
        m0: s3 * Math.PI * 2,
        n: Math.sqrt(MU_EARTH / (a * a * a)),
        ecc: ecc,
        isFutureExtra: i >= BASE_BG_PARTICLES
      });
    }
  }

  function initThree() {
    const wrap = document.getElementById("globeCanvasWrap");
    if (!wrap || typeof THREE === "undefined") return;

    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x050912);

    camera = new THREE.PerspectiveCamera(42, wrap.clientWidth / wrap.clientHeight, 0.1, 100);
    renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(wrap.clientWidth, wrap.clientHeight);
    wrap.appendChild(renderer.domElement);

    // Iluminación espacial realista
    scene.add(new THREE.AmbientLight(0xdbeafe, 0.72));
    const sun = new THREE.DirectionalLight(0xffffff, 1.15);
    sun.position.set(5, 2.2, 4);
    scene.add(sun);
    const rimLight = new THREE.DirectionalLight(0x38bdf8, 0.35);
    rimLight.position.set(-5, -2, -4);
    scene.add(rimLight);

    // Estrellas de fondo
    const starPos = new Float32Array(1800 * 3);
    for (let i = 0; i < 1800; i++) {
      const r = 18 + Math.random() * 28;
      const th = Math.random() * Math.PI * 2;
      const ph = Math.acos(2 * Math.random() - 1);
      starPos[i * 3] = r * Math.sin(ph) * Math.cos(th);
      starPos[i * 3 + 1] = r * Math.cos(ph);
      starPos[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th);
    }
    const starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
    scene.add(new THREE.Points(starGeo, new THREE.PointsMaterial({ color: 0xcbd5e1, size: 0.06, transparent: true, opacity: 0.65 })));

    // Tierra 3D con NASA Blue Marble + respaldo procedural instantáneo
    const earthMat = new THREE.MeshPhongMaterial({
      map: createFallbackEarthTexture(),
      specular: new THREE.Color(0x1e3a5f),
      shininess: 14
    });
    earthMesh = new THREE.Mesh(new THREE.SphereGeometry(1, 64, 64), earthMat);
    scene.add(earthMesh);

    const loader = new THREE.TextureLoader();
    loader.setCrossOrigin("anonymous");
    loader.load(
      "https://unpkg.com/three-globe/example/img/earth-blue-marble.jpg",
      tex => { earthMat.map = tex; earthMat.needsUpdate = true; },
      undefined,
      () => { /* Mantiene textura procedural si está offline */ }
    );
    loader.load(
      "https://unpkg.com/three-globe/example/img/earth-topology.png",
      tex => { earthMat.bumpMap = tex; earthMat.bumpScale = 0.018; earthMat.needsUpdate = true; },
      undefined,
      () => {}
    );

    // Halo atmosférico Fresnel
    const atmosMat = new THREE.ShaderMaterial({
      vertexShader: `
        varying vec3 vNormal;
        void main() {
          vNormal = normalize(normalMatrix * normal);
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }
      `,
      fragmentShader: `
        varying vec3 vNormal;
        void main() {
          float intensity = pow(0.68 - dot(vNormal, vec3(0.0, 0.0, 1.0)), 3.2);
          gl_FragColor = vec4(0.28, 0.66, 0.98, 1.0) * intensity * 0.9;
        }
      `,
      blending: THREE.AdditiveBlending,
      side: THREE.BackSide,
      transparent: true,
      depthWrite: false
    });
    scene.add(new THREE.Mesh(new THREE.SphereGeometry(1.065, 64, 64), atmosMat));

    // Capas esféricas 3D para Corredores de Altitud (Tab 3)
    const shellGeo = new THREE.SphereGeometry(1, 48, 32);
    corridorShellInner = new THREE.Mesh(
      shellGeo,
      new THREE.MeshBasicMaterial({ color: 0x22c55e, transparent: true, opacity: 0.14, side: THREE.DoubleSide, depthWrite: false })
    );
    corridorShellOuter = new THREE.Mesh(
      shellGeo,
      new THREE.MeshBasicMaterial({ color: 0x22c55e, wireframe: true, transparent: true, opacity: 0.18, depthWrite: false })
    );
    corridorShellInner.visible = false;
    corridorShellOuter.visible = false;
    scene.add(corridorShellInner);
    scene.add(corridorShellOuter);

    const sprite = createPointSprite();

    // Nube de población de fondo
    buildBackgroundPopulation();
    const bgGeo = new THREE.BufferGeometry();
    bgGeo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(MAX_BG_PARTICLES * 3), 3));
    bgGeo.setAttribute("color", new THREE.BufferAttribute(new Float32Array(MAX_BG_PARTICLES * 3), 3));
    bgPoints = new THREE.Points(bgGeo, new THREE.PointsMaterial({
      size: 0.022,
      map: sprite,
      vertexColors: true,
      transparent: true,
      opacity: 0.85,
      depthWrite: false,
      blending: THREE.AdditiveBlending
    }));
    scene.add(bgPoints);

    // Catálogo inspeccionable (objetos clickeables)
    const catGeo = new THREE.BufferGeometry();
    catGeo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(catalog.length * 3), 3));
    catGeo.setAttribute("color", new THREE.BufferAttribute(new Float32Array(catalog.length * 3), 3));
    catalogPoints = new THREE.Points(catGeo, new THREE.PointsMaterial({
      size: 0.044,
      map: sprite,
      vertexColors: true,
      transparent: true,
      opacity: 0.98,
      depthWrite: false
    }));
    scene.add(catalogPoints);

    // Anillo orbital, marcador de selección, subpunto terrestre y línea nadir
    orbitLine = new THREE.Line(
      new THREE.BufferGeometry(),
      new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.78 })
    );
    scene.add(orbitLine);

    selectedMarker = new THREE.Mesh(
      new THREE.SphereGeometry(0.022, 16, 16),
      new THREE.MeshBasicMaterial({ color: 0xffffff })
    );
    scene.add(selectedMarker);

    subpointMarker = new THREE.Mesh(
      new THREE.RingGeometry(0.014, 0.026, 24),
      new THREE.MeshBasicMaterial({ color: 0x38bdf8, side: THREE.DoubleSide })
    );
    scene.add(subpointMarker);

    tetherLine = new THREE.Line(
      new THREE.BufferGeometry(),
      new THREE.LineBasicMaterial({ color: 0x93c5fd, transparent: true, opacity: 0.65 })
    );
    scene.add(tetherLine);

    // Interacción del mouse / touch
    const dom = renderer.domElement;
    const tooltip = document.getElementById("globeTooltip");

    dom.addEventListener("pointerdown", e => {
      isDragging = true;
      dragMoved = false;
      prevX = e.clientX;
      prevY = e.clientY;
    });

    window.addEventListener("pointerup", () => { isDragging = false; });

    dom.addEventListener("pointermove", e => {
      const rect = dom.getBoundingClientRect();
      if (isDragging) {
        const dx = e.clientX - prevX;
        const dy = e.clientY - prevY;
        if (Math.abs(dx) + Math.abs(dy) > 3) dragMoved = true;
        prevX = e.clientX;
        prevY = e.clientY;
        state.trackSelected = false;
        syncTrackButton();
        targetTheta -= dx * 0.0065;
        targetPhi = Math.max(0.18, Math.min(Math.PI - 0.18, targetPhi - dy * 0.0065));
        tooltip.style.display = "none";
        return;
      }

      // Hover para tooltip
      const hit = pickSatellite(e.clientX - rect.left, e.clientY - rect.top, rect.width, rect.height, 14);
      if (hit) {
        dom.style.cursor = "pointer";
        tooltip.style.display = "block";
        tooltip.style.left = (e.clientX - rect.left + 12) + "px";
        tooltip.style.top = (e.clientY - rect.top - 12) + "px";
        tooltip.innerHTML = `<strong>${hit.name}</strong> · NORAD ${hit.norad}<br><span style="color:#93c5fd">${hit.orbitClass} · ${hit.alt.toFixed(1)} km · ${hit.owner}</span>`;
      } else {
        dom.style.cursor = "grab";
        tooltip.style.display = "none";
      }
    });

    dom.addEventListener("click", e => {
      if (dragMoved) return;
      const rect = dom.getBoundingClientRect();
      const hit = pickSatellite(e.clientX - rect.left, e.clientY - rect.top, rect.width, rect.height, 18);
      if (hit) selectSatellite(hit, true);
    });

    dom.addEventListener("wheel", e => {
      e.preventDefault();
      targetRadius = Math.max(1.55, Math.min(7.5, targetRadius + e.deltaY * 0.0018));
    }, { passive: false });

    window.addEventListener("resize", () => {
      if (!wrap) return;
      camera.aspect = wrap.clientWidth / wrap.clientHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(wrap.clientWidth, wrap.clientHeight);
    });

    updateAllColors();
    selectSatellite(state.selectedSat, true);
    animate();
  }

  function pickSatellite(mx, my, w, h, maxPx) {
    const posArr = catalogPoints.geometry.attributes.position.array;
    const v = new THREE.Vector3();
    let best = null, bestD = maxPx;

    for (let i = 0; i < catalog.length; i++) {
      const sat = catalog[i];
      if (!isOrbitVisible(sat.orbitClass)) continue;
      v.set(posArr[i * 3], posArr[i * 3 + 1], posArr[i * 3 + 2]);
      if (v.lengthSq() < 0.01) continue;
      v.project(camera);
      if (v.z > 1) continue;
      const sx = (v.x * 0.5 + 0.5) * w;
      const sy = (-v.y * 0.5 + 0.5) * h;
      const d = Math.hypot(sx - mx, sy - my);
      if (d < bestD) { bestD = d; best = sat; }
    }
    return best;
  }

  function isOrbitVisible(cls) {
    return state.orbitFilter === "ALL" || state.orbitFilter === cls;
  }

  function evalGovGates(rec) {
    let kp = rec.k_p, kl = rec.k_l, km = rec.k_m, kc = rec.k_c, miss = rec.missing;
    if (!rec.is_hyp && state.govConsents.includes(rec.owner) && kl === "UNKNOWN") {
      kl = "ALLOW";
      kc = "ALLOW";
      miss = "Simulated Art. VIII consent & STM window granted for " + rec.owner +
        (km === "BLOCK" ? " — STILL BLOCKED by active payload shield." : ".");
    }
    const st = [kp, kl, km, kc];
    const kf = st.includes("BLOCK") ? "BLOCK" : (st.includes("UNKNOWN") ? "UNKNOWN" : "ALLOW");
    return { kp, kl, km, kc, kf, miss };
  }

  function updateAllColors() {
    if (!catalogPoints || !bgPoints) return;
    const cArr = catalogPoints.geometry.attributes.color.array;
    const color = new THREE.Color();

    for (let i = 0; i < catalog.length; i++) {
      const s = catalog[i];
      if (state.colorMode === "governance") {
        const g = evalGovGates(s);
        if (g.kf === "ALLOW") color.setHex(0x22c55e);
        else if (g.kf === "BLOCK") color.setHex(0xef4444);
        else color.setHex(0xf59e0b);
      } else if (state.colorMode === "corridor" && state.activeCorridorBand) {
        const inBand = s.alt >= state.activeCorridorBand.lo && s.alt <= state.activeCorridorBand.hi;
        color.setHex(inBand ? 0x38bdf8 : 0x334155);
      } else {
        if (s.orbitClass === "GEO") color.setHex(0xf59e0b);
        else if (s.orbitClass === "MEO") color.setHex(0xa78bfa);
        else if (s.orbitClass === "HEO") color.setHex(0xf472b6);
        else color.setHex(0x7dd3fc);
      }
      cArr[i * 3] = color.r;
      cArr[i * 3 + 1] = color.g;
      cArr[i * 3 + 2] = color.b;
    }
    catalogPoints.geometry.attributes.color.needsUpdate = true;

    // Colores de la nube de población de fondo
    const bArr = bgPoints.geometry.attributes.color.array;
    for (let i = 0; i < MAX_BG_PARTICLES; i++) {
      const m = bgMeta[i];
      if (state.colorMode === "future") {
        if (state.futureScen === "bau" && m.alt >= 480 && m.alt <= 920) {
          color.setHex(m.isFutureExtra ? 0xef4444 : 0xf59e0b);
        } else if (state.futureScen === "clean") {
          color.setHex(0x34d399);
        } else {
          color.setHex(0x60a5fa);
        }
      } else if (state.colorMode === "corridor" && state.activeCorridorBand) {
        const inBand = m.alt >= state.activeCorridorBand.lo && m.alt <= state.activeCorridorBand.hi;
        color.setHex(inBand ? state.activeCorridorBand.hex : 0x1e293b);
      } else {
        if (m.cls === "GEO") color.setHex(0xd99b43);
        else if (m.cls === "MEO") color.setHex(0x818cf8);
        else if (m.cls === "HEO") color.setHex(0xc084fc);
        else color.setHex(0x67e8f9);
      }
      bArr[i * 3] = color.r;
      bArr[i * 3 + 1] = color.g;
      bArr[i * 3 + 2] = color.b;
    }
    bgPoints.geometry.attributes.color.needsUpdate = true;
  }

  function updateOrbitLine(sat, gmstRad) {
    if (!orbitLine || !sat) return;
    const pts = [];
    const periodSec = (2 * Math.PI) / sat.n;
    const steps = 128;
    const nowSec = (Date.now() - state.utcStart) / 1000;
    for (let i = 0; i <= steps; i++) {
      const p = computeSatPosition(sat, nowSec + (i / steps) * periodSec, gmstRad);
      pts.push(new THREE.Vector3(p.x, p.y, p.z));
    }
    orbitLine.geometry.dispose();
    orbitLine.geometry = new THREE.BufferGeometry().setFromPoints(pts);
  }

  function focusCameraOnVec(x, y, z, desiredDist) {
    const r = Math.hypot(x, y, z) || 1;
    targetPhi = Math.acos(Math.max(-0.98, Math.min(0.98, y / r)));
    targetTheta = Math.atan2(x, z);
    if (desiredDist) targetRadius = desiredDist;
  }

  function selectSatellite(sat, flyTo) {
    if (!sat) return;
    state.selectedSat = sat;
    const gmst = getGmstRad(Date.now());
    updateOrbitLine(sat, gmst);
    const p = computeSatPosition(sat, (Date.now() - state.utcStart) / 1000, gmst);
    if (flyTo) {
      const dist = sat.orbitClass === "LEO" ? 2.65 : (sat.orbitClass === "GEO" ? 4.3 : 3.6);
      focusCameraOnVec(p.x, p.y, p.z, dist);
    }
    const selEl = document.getElementById("satSelect");
    if (selEl && selEl.value !== sat.norad) selEl.value = sat.norad;
    renderInspector(p);
  }

  function renderInspector(pos) {
    const sat = state.selectedSat;
    if (!sat) return;
    const nowIso = new Date().toISOString();
    const g = evalGovGates(sat);

    document.getElementById("insName").textContent = sat.name;
    document.getElementById("insMeta").textContent = `NORAD ${sat.norad} · ${sat.owner} · ${sat.type} · Regime ${sat.regime}`;
    document.getElementById("insLat").textContent = pos.lat.toFixed(3) + "°";
    document.getElementById("insLon").textContent = pos.lon.toFixed(3) + "°";
    document.getElementById("insAlt").textContent = sat.alt.toFixed(1) + " km";
    document.getElementById("insSpd").textContent = sat.speed.toFixed(3) + " km/s";
    document.getElementById("insClass").textContent = sat.orbitClass;
    document.getElementById("insTnom").textContent = sat.t_nom !== null ? Number(sat.t_nom).toFixed(4) : "N/A";
    document.getElementById("insDecay").textContent = sat.decay || "—";
    document.getElementById("insProp").textContent = nowIso.replace("T", " ").slice(0, 19) + "Z";

    document.getElementById("insGateBox").innerHTML =
      `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;">
         <span class="lbl">Layer 5 Governance P_K</span>
         <span class="pill ${g.kf}">${g.kf}</span>
       </div>
       <div class="mono" style="font-size:0.75rem;color:#334155;">Gates (P/L/M/C): ${g.kp} / ${g.kl} / ${g.km} / ${g.kc}</div>
       <div style="color:#5c6672;font-size:0.75rem;margin-top:3px;">${g.miss}</div>`;
  }

  function syncTrackButton() {
    const btn = document.getElementById("trackBtn");
    if (!btn) return;
    btn.textContent = state.trackSelected ? "TRACKING ACTIVE (UNLOCK)" : "TRACK SELECTED";
    btn.classList.toggle("primary", !state.trackSelected);
  }

  function setCorridorShell(bandObj) {
    state.activeCorridorBand = bandObj;
    if (!corridorShellInner || !corridorShellOuter) return;
    if (!bandObj) {
      corridorShellInner.visible = false;
      corridorShellOuter.visible = false;
      state.colorMode = state.activeTab === "governance" ? "governance" : (state.activeTab === "future" ? "future" : "orbit");
      updateAllColors();
      return;
    }
    const rIn = altToVisualR(bandObj.lo);
    const rOut = altToVisualR(bandObj.hi);
    corridorShellInner.scale.set(rIn, rIn, rIn);
    corridorShellOuter.scale.set(rOut, rOut, rOut);
    corridorShellInner.material.color.setHex(bandObj.hex);
    corridorShellOuter.material.color.setHex(bandObj.hex);
    corridorShellInner.visible = true;
    corridorShellOuter.visible = true;
    state.colorMode = "corridor";
    targetRadius = 2.85;
    updateAllColors();
  }

  let lastUiTick = 0;
  function animate() {
    requestAnimationFrame(animate);
    const now = Date.now();
    const tSec = (now - state.utcStart) / 1000;
    const gmst = getGmstRad(now);

    // Actualizar nube de fondo
    const bgPos = bgPoints.geometry.attributes.position.array;
    for (let i = 0; i < bgVisibleCount; i++) {
      const m = bgMeta[i];
      if (!isOrbitVisible(m.cls)) {
        bgPos[i * 3] = 0; bgPos[i * 3 + 1] = 0; bgPos[i * 3 + 2] = 0;
        continue;
      }
      const p = computeSatPosition(m, tSec * 6, gmst);
      bgPos[i * 3] = p.x;
      bgPos[i * 3 + 1] = p.y;
      bgPos[i * 3 + 2] = p.z;
    }
    bgPoints.geometry.setDrawRange(0, bgVisibleCount);
    bgPoints.geometry.attributes.position.needsUpdate = true;

    // Actualizar catálogo inspeccionable
    const catPos = catalogPoints.geometry.attributes.position.array;
    let selPos = null;
    for (let i = 0; i < catalog.length; i++) {
      const sat = catalog[i];
      if (!isOrbitVisible(sat.orbitClass)) {
        catPos[i * 3] = 0; catPos[i * 3 + 1] = 0; catPos[i * 3 + 2] = 0;
        continue;
      }
      const p = computeSatPosition(sat, tSec, gmst);
      catPos[i * 3] = p.x;
      catPos[i * 3 + 1] = p.y;
      catPos[i * 3 + 2] = p.z;
      if (sat === state.selectedSat) selPos = p;
    }
    catalogPoints.geometry.attributes.position.needsUpdate = true;

    // Marcador seleccionado y subpunto
    if (selPos) {
      selectedMarker.visible = true;
      subpointMarker.visible = true;
      tetherLine.visible = true;
      selectedMarker.position.set(selPos.x, selPos.y, selPos.z);

      const v = new THREE.Vector3(selPos.x, selPos.y, selPos.z);
      const sub = v.clone().normalize().multiplyScalar(1.006);
      subpointMarker.position.copy(sub);
      subpointMarker.lookAt(sub.clone().multiplyScalar(2));

      tetherLine.geometry.dispose();
      tetherLine.geometry = new THREE.BufferGeometry().setFromPoints([sub, v]);

      if (state.trackSelected) {
        focusCameraOnVec(selPos.x, selPos.y, selPos.z);
      }
    }

    // Cámara suave con inercia
    if (!isDragging && !state.trackSelected) {
      targetTheta += 0.00045;
    }
    camTheta += (targetTheta - camTheta) * 0.08;
    camPhi += (targetPhi - camPhi) * 0.08;
    camRadius += (targetRadius - camRadius) * 0.08;

    camera.position.set(
      camRadius * Math.sin(camPhi) * Math.sin(camTheta),
      camRadius * Math.cos(camPhi),
      camRadius * Math.sin(camPhi) * Math.cos(camTheta)
    );
    camera.lookAt(0, 0, 0);

    // Actualizar reloj UTC y telemetría 4 veces/segundo
    if (now - lastUiTick > 250) {
      lastUiTick = now;
      const utcEl = document.getElementById("utcClock");
      if (utcEl) utcEl.textContent = "UTC " + new Date(now).toISOString().slice(11, 19);
      if (selPos) renderInspector(selPos);
    }

    renderer.render(scene, camera);
  }

  // =========================================================================
  // LÓGICA DE LAS 4 PESTAÑAS
  // =========================================================================
  function switchTab(tabId) {
    state.activeTab = tabId;
    document.querySelectorAll(".nav-tab").forEach(b => b.classList.toggle("active", b.dataset.tab === tabId));
    document.querySelectorAll(".tab-pane").forEach(p => p.classList.toggle("active", p.id === "pane-" + tabId));

    // Sincronizar modo visual de la Tierra 3D según la pestaña activa
    if (tabId === "governance") {
      setCorridorShell(null);
      state.colorMode = "governance";
      bgVisibleCount = BASE_BG_PARTICLES;
      document.getElementById("hudCount").textContent = B.meta.total_leo.toLocaleString();
      document.getElementById("hudSub").textContent = "Layer 5 P_K Governance Audit Active";
    } else if (tabId === "temporal") {
      state.colorMode = state.activeCorridorBand ? "corridor" : "orbit";
      bgVisibleCount = BASE_BG_PARTICLES;
      document.getElementById("hudCount").textContent = B.meta.total_leo.toLocaleString();
      document.getElementById("hudSub").textContent = "Click an altitude shell below to visualize in 3D";
    } else if (tabId === "future") {
      setCorridorShell(null);
      state.colorMode = "future";
      updateFuture();
    } else {
      setCorridorShell(null);
      state.colorMode = "orbit";
      bgVisibleCount = BASE_BG_PARTICLES;
      document.getElementById("hudCount").textContent = B.meta.total_leo.toLocaleString();
      document.getElementById("hudSub").textContent = "Core 2.0 LEO Catalog + MEO/GEO/HEO Ref.";
    }
    updateAllColors();
  }

  function renderGovernanceTab() {
    // Barras de operadores
    const mxOp = Math.max(...B.operators.map(o => o.count));
    document.getElementById("opBars").innerHTML = B.operators.map(o => `
      <div class="op-row" data-op="${o.operator}">
        <strong style="width:195px;">${o.operator}</strong>
        <div class="op-track"><div class="op-fill" style="width:${(o.count / mxOp * 100).toFixed(1)}%"></div></div>
        <span class="mono" style="width:155px;text-align:right;font-size:0.79rem;">${o.count.toLocaleString()} (${o.pct}%)</span>
      </div>
    `).join("");

    document.querySelectorAll(".op-row").forEach(el => {
      el.addEventListener("click", () => {
        const kw = el.dataset.op.split(" ")[0].replace(/[()]/g, "");
        const qIn = document.getElementById("govSearch");
        qIn.value = kw === "Other" ? el.dataset.op.match(/\(([^)]+)\)/)[1] : kw;
        state.govQuery = qIn.value.toLowerCase();
        renderGovTable();
      });
    });

    renderGovTable();
  }

  function renderGovTable() {
    const rows = B.gov_records.map(r => {
      const g = evalGovGates(r);
      return { ...r, ...g };
    });

    const filtered = rows.filter(r =>
      (state.govFilter === "ALL" || r.kf === state.govFilter) &&
      (!state.govQuery || String(r.norad).toLowerCase().includes(state.govQuery) ||
        r.name.toLowerCase().includes(state.govQuery) ||
        r.owner.toLowerCase().includes(state.govQuery))
    );

    const cAllow = rows.filter(r => !r.is_hyp && r.kf === "ALLOW").length;
    const cBlock = rows.filter(r => !r.is_hyp && r.kf === "BLOCK").length;
    const cUnk = rows.filter(r => !r.is_hyp && r.kf === "UNKNOWN").length;
    document.getElementById("govLiveCounts").innerHTML =
      `<span class="pill ALLOW">ALLOW: ${cAllow}</span> <span class="pill BLOCK">BLOCK: ${cBlock}</span> <span class="pill UNKNOWN">UNKNOWN: ${cUnk}</span>`;

    document.getElementById("govTableBody").innerHTML = filtered.map(r => `
      <tr class="${r.is_hyp ? "hyp-row" : "clickable-row"}" data-norad="${r.norad}">
        <td><strong>${r.norad}</strong><br><span style="color:#5c6672">${r.name}</span></td>
        <td><strong>${r.owner}</strong><br><span style="color:#5c6672">${r.alt} km (${r.type})</span></td>
        <td>${r.regime}</td>
        <td class="mono">${r.t_nom}</td>
        <td class="mono">${r.kp}/${r.kl}/${r.km}/${r.kc}</td>
        <td><span class="pill ${r.kf}">${r.kf}</span></td>
        <td><div>${r.miss}</div><div style="color:#5c6672;font-size:0.76rem;margin-top:2px;">Decay: ${r.decay}</div></td>
        <td>${r.is_hyp ? '<span style="color:#5c6672;font-size:0.75rem;">Demo</span>' : `<button class="btn sm inspect-btn" data-norad="${r.norad}">Inspect 3D</button>`}</td>
      </tr>
    `).join("");

    document.querySelectorAll(".inspect-btn").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const sat = catalogMap.get(String(btn.dataset.norad));
        if (sat) {
          selectSatellite(sat, true);
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      });
    });

    if (state.colorMode === "governance") updateAllColors();
  }

  function renderTemporalTab() {
    document.getElementById("corTb").innerHTML = B.corridors.map((c, idx) => {
      const cls = c.status.startsWith("CLEAN") ? "CLEAN" : (c.status.startsWith("MOD") ? "MOD" : "CONG");
      return `
        <tr class="clickable-row corridor-row" data-idx="${idx}">
          <td><strong>${c.band}</strong></td>
          <td class="mono">${c.active.toLocaleString()}</td>
          <td class="mono">${c.debris.toLocaleString()}</td>
          <td class="mono"><strong>${c.total.toLocaleString()}</strong></td>
          <td><span class="pill ${cls}">${c.status}</span></td>
          <td><button class="btn sm">Show 3D Shell</button></td>
        </tr>
      `;
    }).join("");

    document.querySelectorAll(".corridor-row").forEach(row => {
      row.addEventListener("click", () => {
        const c = B.corridors[Number(row.dataset.idx)];
        const parts = c.band.replace(/[^\d–-]/g, "").split(/[–-]/);
        const lo = Number(parts[0]), hi = Number(parts[1]);
        const hex = c.status.startsWith("CLEAN") ? 0x22c55e : (c.status.startsWith("MOD") ? 0xf59e0b : 0xef4444);

        const isSame = state.activeCorridorBand && state.activeCorridorBand.lo === lo;
        document.querySelectorAll(".corridor-row").forEach(r => r.classList.remove("row-selected"));
        if (isSame) {
          setCorridorShell(null);
        } else {
          row.classList.add("row-selected");
          setCorridorShell({ lo, hi, hex, band: c.band });
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      });
    });

    document.getElementById("decTb").innerHTML = B.temporal_records.map(r => `
      <tr class="clickable-row">
        <td><strong>${r.norad}</strong><br><span style="color:#5c6672">${r.name}</span></td>
        <td><strong>${r.owner}</strong><br><span style="color:#5c6672">${r.launch}</span></td>
        <td class="mono">${r.alt} km</td>
        <td><strong>${r.decay}</strong></td>
        <td>${r.note}</td>
        <td><button class="btn sm decay-3d-btn" data-norad="${r.norad}">Inspect 3D</button></td>
      </tr>
    `).join("");

    document.querySelectorAll(".decay-3d-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        const sat = catalogMap.get(String(btn.dataset.norad));
        if (sat) {
          selectSatellite(sat, true);
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      });
    });
  }

  function updateFuture() {
    const BASE = B.meta.total_leo;
    const yr = state.futureYear;
    const dt = yr - 2026;
    const scen = state.futureScen;

    document.getElementById("yrLabel").textContent = yr;
    document.getElementById("yrSlider").value = yr;
    ["bau", "rules", "clean"].forEach(k => {
      document.getElementById("btn-" + k).classList.toggle("active", k === scen);
    });

    let totalObjs, peakBand, cleanSlots, riskTag, riskLabel;
    if (scen === "bau") {
      totalObjs = Math.round(BASE + dt * 1150 + Math.pow(dt, 1.45) * 35);
      peakBand = "500–900 km (Severe multi-shell crowding)";
      cleanSlots = Math.max(5, Math.round(68 - dt * 0.85)) + "%";
      riskTag = dt > 15 ? "HIGH" : "MOD";
      riskLabel = dt > 15 ? "Critical Cascade Risk" : "Rising Congestion";
    } else if (scen === "rules") {
      totalObjs = Math.round(BASE + dt * 420);
      peakBand = "500–650 km (Managed turnover)";
      cleanSlots = Math.max(38, Math.round(68 - dt * 0.32)) + "%";
      riskTag = dt > 40 ? "MOD" : "LOW";
      riskLabel = "Stabilized Lower LEO";
    } else {
      totalObjs = Math.round(BASE + dt * 190 - Math.min(dt * 45, 2800));
      peakBand = "500–600 km (ADR clears 750–900 km bottlenecks)";
      cleanSlots = Math.min(88, Math.round(68 + dt * 0.22)) + "%";
      riskTag = "LOW";
      riskLabel = "Equitable & Sustainable Commons";
    }

    // Actualizar densidad 3D en vivo cuando estamos en Tab Future
    if (state.activeTab === "future") {
      const ratio = totalObjs / BASE;
      bgVisibleCount = Math.min(MAX_BG_PARTICLES, Math.max(2800, Math.round(BASE_BG_PARTICLES * ratio)));
      document.getElementById("hudCount").textContent = totalObjs.toLocaleString();
      document.getElementById("hudSub").textContent = `Simulated ${yr} Sky · ${scen.toUpperCase()} Scenario`;
      updateAllColors();
    }

    document.getElementById("futureMetrics").innerHTML = `
      <div class="kpi-card"><div class="lbl">Projected LEO Objects (${yr})</div><div class="kpi-val mono">${totalObjs.toLocaleString()}</div></div>
      <div class="kpi-card"><div class="lbl">Primary Accumulation Shell</div><div class="kpi-val" style="font-size:1rem;padding-top:6px;">${peakBand}</div></div>
      <div class="kpi-card"><div class="lbl">Usable Clean Corridors</div><div class="kpi-val mono" style="color:var(--green)">${cleanSlots}</div></div>
      <div class="kpi-card"><div class="lbl">Environmental Status</div><div style="margin-top:10px;"><span class="pill ${riskTag}">${riskLabel}</span></div></div>
    `;

    const net = scen === "bau" ? ["HIGH", "Frequent avoidance maneuvers increase latency & costs."] : ["LOW", "Predictable constellation upkeep and rural broadband."];
    const wx = scen === "bau" ? ["MOD", "Polar weather orbits (700–850 km) face higher debris flux."] : ["LOW", "Protected polar corridors preserve storm forecasting."];
    const ast = scen === "bau" ? ["HIGH", "Dense sunlit LEO shells create persistent observatory streaks."] : ["MOD", "Lower-altitude de-orbiting reduces twilight interference."];
    const gps = ["LOW", "Minimal direct impact: GPS/GNSS orbits in MEO (~20,200 km), far above LEO."];
    const iCard = (t, a) => `<div class="kpi-card"><strong>${t}</strong><div style="margin:6px 0;"><span class="pill ${a[0]}">${a[0]} IMPACT</span></div><div style="font-size:0.8rem;color:var(--muted);">${a[1]}</div></div>`;
    document.getElementById("futureImpacts").innerHTML =
      iCard("Satellite Internet (LEO)", net) + iCard("Weather & Climate Satellites", wx) +
      iCard("Ground-Based Astronomy", ast) + iCard("GPS / Navigation (MEO)", gps);

    const aud = document.getElementById("audience").value;
    const shareUrl = `${window.location.origin}${window.location.pathname}?tab=future&year=${yr}&scen=${scen}`;
    document.getElementById("briefBox").innerHTML =
      `<strong>Shareable Briefing Card (${aud} · Year ${yr}):</strong> Under the <em>${scen.toUpperCase()}</em> trajectory, Low Earth Orbit holds ~<strong>${totalObjs.toLocaleString()}</strong> objects with <strong>${cleanSlots}</strong> clean corridor availability for emerging nations. Direct impact on GPS remains low (MEO altitude), whereas LEO broadband and polar weather satellites depend on 5-year disposal rules and governed debris remediation.<br><span class="mono" style="font-size:0.76rem;color:var(--muted);">Direct Link: ${shareUrl}</span>`;
  }

  // =========================================================================
  // INICIALIZACIÓN DE CONTROLES DOM
  // =========================================================================
  function bindUI() {
    // Selector desplegable de satélites
    const sel = document.getElementById("satSelect");
    sel.innerHTML = catalog.slice(0, 260).map(s =>
      `<option value="${s.norad}">${s.name} · NORAD ${s.norad} (${s.orbitClass})</option>`
    ).join("");
    sel.addEventListener("change", () => {
      const s = catalogMap.get(sel.value);
      if (s) selectSatellite(s, true);
    });

    // Buscador NORAD / Nombre
    function doSearch() {
      const q = document.getElementById("satSearchInput").value.trim().toLowerCase();
      if (!q) return;
      const found = catalog.find(s => s.norad.toLowerCase() === q || s.name.toLowerCase().includes(q));
      if (found) selectSatellite(found, true);
    }
    document.getElementById("findBtn").addEventListener("click", doSearch);
    document.getElementById("satSearchInput").addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });
    document.getElementById("issBtn").addEventListener("click", () => {
      const iss = catalogMap.get("25544");
      if (iss) selectSatellite(iss, true);
    });

    // Botones ALL / LEO / MEO / GEO / HEO
    document.querySelectorAll(".orbit-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        state.orbitFilter = btn.dataset.orbit;
        document.querySelectorAll(".orbit-btn").forEach(b => b.classList.toggle("active", b === btn));
      });
    });

    // Track Selected & Reset Camera
    document.getElementById("trackBtn").addEventListener("click", () => {
      state.trackSelected = !state.trackSelected;
      syncTrackButton();
    });
    document.getElementById("resetCamBtn").addEventListener("click", () => {
      state.trackSelected = false;
      syncTrackButton();
      targetTheta = -1.25; targetPhi = 1.28; targetRadius = 3.25;
      setCorridorShell(null);
      document.querySelectorAll(".corridor-row").forEach(r => r.classList.remove("row-selected"));
    });

    // Pestañas principales
    document.querySelectorAll(".nav-tab").forEach(btn => {
      btn.addEventListener("click", () => switchTab(btn.dataset.tab));
    });

    // Controles Governance
    document.querySelectorAll(".ow-chk").forEach(chk => {
      chk.addEventListener("change", () => {
        state.govConsents = Array.from(document.querySelectorAll(".ow-chk:checked")).map(x => x.value);
        renderGovTable();
      });
    });
    document.querySelectorAll(".gov-flt").forEach(btn => {
      btn.addEventListener("click", () => {
        state.govFilter = btn.dataset.flt;
        document.querySelectorAll(".gov-flt").forEach(b => b.classList.toggle("active", b === btn));
        renderGovTable();
      });
    });
    document.getElementById("govSearch").addEventListener("input", e => {
      state.govQuery = e.target.value.toLowerCase();
      renderGovTable();
    });

    // Controles Future Sky
    document.getElementById("yrSlider").addEventListener("input", e => {
      state.futureYear = parseInt(e.target.value, 10);
      updateFuture();
    });
    ["bau", "rules", "clean"].forEach(k => {
      document.getElementById("btn-" + k).addEventListener("click", () => {
        state.futureScen = k;
        updateFuture();
      });
    });
    document.getElementById("audience").addEventListener("change", updateFuture);
    document.getElementById("copyBriefBtn").addEventListener("click", () => {
      const shareUrl = `${window.location.origin}${window.location.pathname}?tab=future&year=${state.futureYear}&scen=${state.futureScen}`;
      if (navigator.clipboard) navigator.clipboard.writeText(shareUrl);
      const msg = document.getElementById("copyMsg");
      msg.textContent = "Link copied!";
      setTimeout(() => { msg.textContent = ""; }, 2800);
    });
  }

  window.addEventListener("DOMContentLoaded", () => {
    bindUI();
    renderGovernanceTab();
    renderTemporalTab();
    updateFuture();
    initThree();
    switchTab(state.activeTab);
  });
})();
"""
Path("odi-engine.js").write_text(JS.strip() + "\n", encoding="utf-8")

# 4) Plantilla HTML unificada (4 pestañas en vivo con la Tierra 3D compartida)
def render_html(initial_tab: str, page_title: str) -> str:
    m = bundle["meta"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{page_title}</title>
  <link rel="stylesheet" href="odi-suite.css" />
</head>
<body data-initial-tab="{initial_tab}">
  <header class="topbar">
    <div class="brand">
      <span class="brand-badge">VSL</span>
      <span>VEHICLE SYSTEMS LAB · VEHICLE-ODI 2.0</span>
    </div>
    <nav class="nav-tabs">
      <button class="nav-tab" data-tab="map">1. Live Orbital Map</button>
      <button class="nav-tab" data-tab="governance">2. Governance P_K &amp; Operators</button>
      <button class="nav-tab" data-tab="temporal">3. Decay &amp; Clean Corridors</button>
      <button class="nav-tab" data-tab="future">4. Future Sky (2035–2100)</button>
    </nav>
  </header>

  <main class="container">
    <!-- Live Status Banner -->
    <div class="status-bar">
      <div class="status-left">
        <span class="live-dot"></span>
        <strong>LIVE PROPAGATION</strong>
        <span style="color:var(--muted);">
          {m['total_leo']:,} Core 2.0 LEO objects ({m['active']:,} active · {m['debris_rb']:,} debris/R/B) · Real Earth Reference
        </span>
      </div>
      <div class="mono" id="utcClock" style="font-weight:700;">UTC --:--:--</div>
    </div>

    <!-- Search & Orbit Filter Toolbar -->
    <div class="globe-toolbar">
      <div>
        <div class="lbl" style="margin-bottom:6px;">Find Satellite / NORAD</div>
        <div class="search-group">
          <input type="text" id="satSearchInput" placeholder="ISS, STARLINK, ENVISAT, 52116..." style="min-width:220px;" />
          <select id="satSelect" style="max-width:280px;"></select>
          <button class="btn primary" id="findBtn">FIND</button>
          <button class="btn" id="issBtn">ISS</button>
        </div>
      </div>
      <div class="orbit-pills">
        <button class="btn orbit-btn active" data-orbit="ALL">ALL</button>
        <button class="btn orbit-btn" data-orbit="LEO">LEO</button>
        <button class="btn orbit-btn" data-orbit="MEO">MEO</button>
        <button class="btn orbit-btn" data-orbit="GEO">GEO</button>
        <button class="btn orbit-btn" data-orbit="HEO">HEO</button>
      </div>
    </div>

    <!-- Interactive 3D Earth + Selected Satellite Inspector -->
    <section class="mission-grid">
      <div class="globe-card">
        <div id="globeCanvasWrap"></div>
        <div id="globeTooltip" class="globe-tooltip"></div>

        <div class="hud-box hud-tl">
          <div class="hud-num mono" id="hudCount">{m['total_leo']:,}</div>
          <div class="hud-sub" id="hudSub">Core 2.0 LEO Catalog + MEO/GEO/HEO Ref.</div>
        </div>

        <div class="hud-box hud-tr">
          <div style="font-size:0.72rem;font-weight:700;letter-spacing:0.08em;">LIVE 3D PROPAGATION</div>
          <div class="hud-sub">Kepler/UTC · Interactive WebGL Globe</div>
        </div>

        <div class="hud-box hud-bl">
          Earth imagery · NASA Blue Marble reference · Drag to rotate · Wheel to zoom · Click object to inspect
        </div>

        <div class="hud-box hud-br">
          <button class="hud-btn" id="resetCamBtn">Reset View</button>
        </div>
      </div>

      <aside class="inspector-card">
        <div>
          <div class="lbl">Selected Satellite</div>
          <div class="sat-title" id="insName">STARLINK-3735</div>
          <div class="sat-meta mono" id="insMeta">NORAD 52116 · US · PAY</div>

          <div class="section-rule">
            <div class="lbl" style="color:#1d4ed8;">Propagated Position + Earth Subpoint</div>
            <div class="telem-grid">
              <div class="telem-cell"><div class="lbl">Latitude</div><div class="telem-val mono" id="insLat">--</div></div>
              <div class="telem-cell"><div class="lbl">Longitude</div><div class="telem-val mono" id="insLon">--</div></div>
              <div class="telem-cell"><div class="lbl">Altitude</div><div class="telem-val mono" id="insAlt">--</div></div>
              <div class="telem-cell"><div class="lbl">Speed</div><div class="telem-val mono" id="insSpd">--</div></div>
              <div class="telem-cell"><div class="lbl">Orbit Class</div><div class="telem-val mono" id="insClass">LEO</div></div>
              <div class="telem-cell"><div class="lbl">T_nominal</div><div class="telem-val mono" id="insTnom">--</div></div>
              <div class="telem-cell"><div class="lbl">Est. Decay</div><div class="telem-val" style="font-size:0.82rem;" id="insDecay">--</div></div>
              <div class="telem-cell"><div class="lbl">Propagated For</div><div class="telem-val mono" style="font-size:0.78rem;" id="insProp">--</div></div>
            </div>
          </div>

          <div class="gate-strip" id="insGateBox"></div>
        </div>

        <div>
          <button class="btn primary" id="trackBtn" style="width:100%;">TRACK SELECTED</button>
          <p class="semantics-note">
            <strong>Data semantics:</strong> Positions are propagated in real time against UTC. Radial spacing is visually compressed for readability across LEO/MEO/GEO/HEO shells. High <span class="mono">T_nominal</span> never implies automated intervention authority without Layer 5 <span class="mono">P_K</span> verification.
          </p>
        </div>
      </aside>
    </section>

    <!-- ===================================================================== -->
    <!-- PESTAÑA 1: LIVE ORBITAL MAP SUMMARY -->
    <!-- ===================================================================== -->
    <section class="tab-pane" id="pane-map">
      <div class="grid-4">
        <div class="kpi-card">
          <div class="lbl">Total LEO Audited (200–2,000 km)</div>
          <div class="kpi-val mono">{m['total_leo']:,}</div>
        </div>
        <div class="kpi-card">
          <div class="lbl">Active Operational Payloads</div>
          <div class="kpi-val mono" style="color:var(--green);">{m['active']:,}</div>
        </div>
        <div class="kpi-card">
          <div class="lbl">Debris &amp; Rocket Bodies</div>
          <div class="kpi-val mono" style="color:var(--amber);">{m['debris_rb']:,}</div>
        </div>
        <div class="kpi-card">
          <div class="lbl">Unauthorized Auto-Interventions</div>
          <div class="kpi-val mono" style="color:var(--green);">0 (100% Guarded)</div>
        </div>
      </div>

      <div class="panel">
        <div class="lbl">Unified Interactive Architecture</div>
        <p style="font-size:0.88rem;color:#334155;margin:8px 0 0;">
          Use the navigation tabs above to switch between <strong>Live Orbital Inspection</strong>, the <strong>Layer 5 Governance Sandbox (<span class="mono">P_K</span>)</strong>, <strong>3D Altitude Shell Corridors</strong>, and <strong>Future Sky Scenarios (2026–2100)</strong>. Every control dynamically updates the 3D Earth viewport in real time.
        </p>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- PESTAÑA 2: GOVERNANCE P_K & OPERATORS -->
    <!-- ===================================================================== -->
    <section class="tab-pane" id="pane-governance">
      <div class="panel">
        <div class="lbl">Plain-Language Guide · Core 2.0 Open Governance</div>
        <div class="gloss-grid">
          <div class="gloss-item"><strong>T_nominal (0–1):</strong> Modeled orbital tension score. High score means crowded risk, <em>not</em> permission to intervene.</div>
          <div class="gloss-item"><strong>P_K &amp; Gates (P/L/M/C):</strong> Four locks: <em>Physical</em> reachability, <em>Legal</em> Art. VIII consent, <em>Mission</em> active-satellite shield, <em>Coordination</em> freshness.</div>
          <div class="gloss-item"><strong>Regimes A1–A5:</strong> <em>A1</em> dense congestion, <em>A2</em> natural decay recovery, <em>A3</em> high persistence, <em>A4–A5</em> debris/rocket clusters.</div>
          <div class="gloss-item"><strong>OTI_ref:</strong> Frozen 2026 reference ruler so future years can be compared fairly without shifting baselines.</div>
        </div>
      </div>

      <div class="panel">
        <div class="lbl" style="margin-bottom:10px;">LEO Occupation by Operator / Constellation (Click an operator to filter table)</div>
        <div id="opBars"></div>
      </div>

      <div class="panel">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
          <div class="lbl">Interactive What-If Policy Sandbox (Recolors 3D Earth Live)</div>
          <div id="govLiveCounts"></div>
        </div>

        <div class="sandbox-bar">
          <span>Simulate Outer Space Treaty Art. VIII consent &amp; STM window for:</span>
          <label><input type="checkbox" class="ow-chk" value="CIS" /> CIS</label>
          <label><input type="checkbox" class="ow-chk" value="US" /> US</label>
          <label><input type="checkbox" class="ow-chk" value="PRC" /> PRC</label>
          <label><input type="checkbox" class="ow-chk" value="ESA" /> ESA</label>
          <label><input type="checkbox" class="ow-chk" value="FR" /> FR</label>
        </div>

        <div class="globe-toolbar" style="margin-bottom:12px;">
          <div class="search-group">
            <button class="btn sm gov-flt active" data-flt="ALL">All Audited (250)</button>
            <button class="btn sm gov-flt" data-flt="ALLOW">ALLOW</button>
            <button class="btn sm gov-flt" data-flt="BLOCK">BLOCK</button>
            <button class="btn sm gov-flt" data-flt="UNKNOWN">UNKNOWN</button>
            <input type="text" id="govSearch" placeholder="Search NORAD, Starlink, Cosmos..." style="min-width:220px;padding:6px 10px;" />
          </div>
          <div class="search-group">
            <a class="btn sm" href="odi_open_governance_dataset.csv" download>Download Open CSV</a>
          </div>
        </div>

        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>NORAD / Object</th>
                <th>Owner / Alt</th>
                <th>Regime</th>
                <th>T_nominal</th>
                <th>Gates (P/L/M/C)</th>
                <th>P_K</th>
                <th>Specific Missing Evidence &amp; Decay</th>
                <th>3D Globe</th>
              </tr>
            </thead>
            <tbody id="govTableBody"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- PESTAÑA 3: DECAY & CLEAN CORRIDORS -->
    <!-- ===================================================================== -->
    <section class="tab-pane" id="pane-temporal">
      <div class="panel">
        <div class="lbl">UNOOSA Sustainable Orbit Architecture · Click any altitude band to highlight its 3D shell on Earth</div>
        <h2 style="margin:6px 0 12px;font-size:1.25rem;">LEO Altitude Shell Architecture (200–2,000 km)</h2>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Altitude Band</th>
                <th>Active Satellites</th>
                <th>Debris &amp; Rocket Bodies</th>
                <th>Total Objects</th>
                <th>Corridor Status</th>
                <th>3D Shell</th>
              </tr>
            </thead>
            <tbody id="corTb"></tbody>
          </table>
        </div>
      </div>

      <div class="panel">
        <div class="lbl" style="margin-bottom:10px;">Objects in Natural Decay / Regime A2 Slot-Release Window (&lt;420 km)</div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>NORAD / Object</th>
                <th>Owner / Launch</th>
                <th>Mean Alt</th>
                <th>Est. Time to Re-entry (± Error)</th>
                <th>Architecture Note</th>
                <th>3D Globe</th>
              </tr>
            </thead>
            <tbody id="decTb"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- PESTAÑA 4: FUTURE SKY (2035–2100) -->
    <!-- ===================================================================== -->
    <section class="tab-pane" id="pane-future">
      <div class="quote-banner">
        “Near-Earth space belongs to everyone, and everyone should be able to see what future we are leaving behind.”
        <div style="font-size:0.78rem;color:#94a3b8;margin-top:4px;">
          Interactive 3D Scenario Explorer (2026–2100) · Anchored to Core 2.0 ({m['total_leo']:,} LEO objects) &amp; ESA MASTER / NASA LEGEND framing
        </div>
      </div>

      <div class="panel">
        <div class="lbl">1. Choose Policy Trajectory &amp; Slide Target Year (3D Earth Cloud Updates Live)</div>
        <h2 style="margin:4px 0 10px;">What will the sky look like in <span id="yrLabel" class="mono">2050</span>?</h2>
        <input type="range" id="yrSlider" min="2026" max="2100" value="2050" step="1" style="width:100%;accent-color:#111418;" />
        <div class="mono" style="display:flex;justify-content:space-between;font-size:0.76rem;color:var(--muted);margin-top:4px;">
          <span>2026 ({m['total_leo']:,})</span><span>2035</span><span>2050</span><span>2075</span><span>2100</span>
        </div>

        <div class="scen-grid">
          <div class="scen-btn" id="btn-bau">
            <strong>Scenario A: Business as Usual</strong>
            <div style="font-size:0.82rem;color:var(--muted);margin-top:4px;">High launch cadence continues; low disposal compliance; zero active debris removal.</div>
          </div>
          <div class="scen-btn active" id="btn-rules">
            <strong>Scenario B: Rule Compliance (5-Yr PMD)</strong>
            <div style="font-size:0.82rem;color:var(--muted);margin-top:4px;">Operators enforce 5-year post-mission de-orbit rules, stabilizing lower LEO shells.</div>
          </div>
          <div class="scen-btn" id="btn-clean">
            <strong>Scenario C: Compliance + Active Cleanup (ADR)</strong>
            <div style="font-size:0.82rem;color:var(--muted);margin-top:4px;">PMD rules plus governed removal (P_K = ALLOW) of top high-tension objects each year.</div>
          </div>
        </div>
      </div>

      <div class="grid-4" id="futureMetrics"></div>

      <div class="panel">
        <div class="lbl" style="margin-bottom:12px;">2. How This Affects Everyday Life on Earth</div>
        <div class="grid-4" id="futureImpacts" style="margin-bottom:0;"></div>
      </div>

      <div class="panel">
        <div class="lbl">3. Scientific Framing &amp; Shareable Civic Briefing</div>
        <p style="font-size:0.86rem;color:#334155;">
          <strong>Methodological Transparency:</strong> Exact pairwise collisions decades ahead cannot be predicted deterministically. Following standards established by <strong>ESA MASTER / DELTA</strong> and <strong>NASA LEGEND</strong>, these trajectories represent <em>policy sensitivity scenarios</em> anchored to the frozen 2026 SATCAT population ({m['active']:,} active payloads and {m['debris_rb']:,} debris/rocket bodies).
        </p>
        <div class="search-group" style="margin-top:10px;">
          <span class="lbl">Briefing for:</span>
          <select id="audience">
            <option value="Schools & Students">Schools &amp; Students</option>
            <option value="Universities & Researchers">Universities &amp; Researchers</option>
            <option value="Journalists & Policy Makers">Journalists &amp; Policy Makers</option>
          </select>
          <button class="btn primary sm" id="copyBriefBtn">Copy Shareable Link</button>
          <span id="copyMsg" style="font-size:0.78rem;color:var(--green);font-weight:700;"></span>
        </div>
        <div class="brief-box" id="briefBox"></div>
      </div>
    </section>

    <footer class="footer-seal">
      <div><strong>VEHICLE-ODI 2.0</strong> · Roberto Borda Milan · Vehicle Systems Lab (doi: 10.3389/frspt.2026.1875541)</div>
      <div class="mono">Source SHA-256: {m['source_sha256'][:16]}… · Bundle SHA-256: {m['bundle_sha256'][:16]}…</div>
    </footer>
  </main>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script src="odi-bundle-data.js"></script>
  <script src="odi-engine.js"></script>
</body>
</html>
"""

# Generar archivo unificado principal + las 4 entradas sincronizadas por pestaña
pages = [
    ("vehicle-odi-unified.html", "map", "VEHICLE-ODI 2.0 | Live Orbital Map & Open Governance Suite"),
    ("vehicle-odi-map.html", "map", "VEHICLE-ODI 2.0 | Live Orbital Map"),
    ("vehicle-odi-governance.html", "governance", "VEHICLE-ODI 2.0 | Governed Admissibility P_K"),
    ("vehicle-odi-temporal.html", "temporal", "VEHICLE-ODI 2.0 | Decay & Clean Corridors"),
    ("vehicle-odi-future.html", "future", "VEHICLE-ODI 2.0 | Future Sky Scenarios (2035–2100)")
]

for fname, tab, title in pages:
    Path(fname).write_text(render_html(tab, title), encoding="utf-8")

print("OK: Suite 3D unificada generada:")
print(" - odi-suite.css")
print(" - odi-bundle-data.js")
print(" - odi-engine.js")
for fname, _, _ in pages:
    print(f" - {fname}")