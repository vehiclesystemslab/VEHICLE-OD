import csv, json, hashlib
from pathlib import Path
from collections import defaultdict, Counter

CSV_PATH = Path(r"E:\septiembre\ODIEXP_001_2026_BUILD_R4\ODIEXP_001_2026\results\full_20260914T063224Z\primary\odi_v2_objects.csv")

def sf(v, d=0.0):
    try: return float(v) if v not in ("", None, "NA", "NaN", "nan") else d
    except: return d

def decay_estimate(alt_km):
    if alt_km < 300: return "1 – 6 months", "±50% (solar flux)"
    if alt_km < 400: return "6 months – 2.5 yrs", "±40%"
    if alt_km < 500: return "2 – 7 yrs", "±35%"
    if alt_km < 600: return "7 – 20 yrs", "±30%"
    if alt_km < 750: return "25 – 90 yrs", "±25%"
    if alt_km < 900: return "100 – 300 yrs", "±25%"
    return "> 500 – 2,000+ yrs", "Effectively permanent"

def detect_operator(name, owner):
    n = (name or "").upper()
    if "STARLINK" in n: return "SpaceX (Starlink)"
    if "ONEWEB" in n: return "Eutelsat OneWeb"
    if "IRIDIUM" in n: return "Iridium"
    if "PLANET" in n or "FLOCK" in n or "DOVE" in n: return "Planet Labs"
    if "SPIRE" in n or "LEMUR" in n: return "Spire Global"
    if "KUIPER" in n: return "Amazon Kuiper"
    if "QIANFAN" in n or "G60" in n: return "Spacesail (Qianfan)"
    if "COSMOS" in n: return "Roscosmos / CIS State"
    if "CZ-" in n or "YAOGAN" in n: return "CASC / PRC State"
    if "SL-" in n: return "CIS Rocket Bodies"
    return f"Other ({owner or 'UNK'})"

input_sha = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
total_leo, active_count, debris_rb_count = 0, 0, 0
operators = Counter()
alt_bins = defaultdict(lambda: {"active": 0, "debris": 0})
decades = defaultdict(lambda: {"total": 0, "a2": 0, "sum_t": 0.0})

gov_records = [
    {
        "norad": "HYP-001", "name": "[HYPOTHETICAL] MULTILATERAL ADR DEMO", "owner": "ESA", "type": "R/B",
        "alt": 780.0, "regime": "A1", "t_nom": 0.965000, "u": 0.08, "gp_age": 0.4,
        "k_p": "ALLOW", "k_l": "ALLOW", "k_m": "ALLOW", "k_c": "ALLOW", "k_final": "ALLOW",
        "missing": "None — All 4 gates verified (Art. VIII consent + fresh TLE + inactive R/B).",
        "decay": "100 – 300 yrs (±25%)", "is_hyp": True
    },
    {
        "norad": "HYP-002", "name": "[HYPOTHETICAL] ACTIVE PAYLOAD SHIELD", "owner": "US", "type": "PAY",
        "alt": 550.0, "regime": "A1", "t_nom": 0.942000, "u": 0.11, "gp_age": 0.5,
        "k_p": "ALLOW", "k_l": "ALLOW", "k_m": "BLOCK", "k_c": "ALLOW", "k_final": "BLOCK",
        "missing": "Blocked permanently by K_mission: Active operational satellite (+) cannot be removed.",
        "decay": "7 – 20 yrs (±30%)", "is_hyp": True
    }
]

temporal_records, all_high_tension = [], []

with CSV_PATH.open("r", encoding="utf-8", errors="replace") as f:
    for r in csv.DictReader(f):
        alt = sf(r.get("MEAN_ALT_KM"), -1)
        if not (200 <= alt <= 2000): continue
        total_leo += 1
        is_act = str(r.get("IS_ACTIVE_PAYLOAD", "")).strip().lower() in ("true", "1", "yes") or (r.get("OPS_STATUS_CODE") in ("+", "P", "B", "S", "X"))
        if is_act: active_count += 1
        else: debris_rb_count += 1

        op = detect_operator(r.get("OBJECT_NAME"), r.get("OWNER"))
        operators[op] += 1
        bin_k = int(alt // 100) * 100
        if is_act: alt_bins[bin_k]["active"] += 1
        else: alt_bins[bin_k]["debris"] += 1

        t_nom = sf(r.get("T_NOMINAL"), 0.0)
        u_val = sf(r.get("U"), 0.5)
        gp_age = sf(r.get("GP_AGE_DAYS"), -1.0)
        owner = (r.get("OWNER") or "UNK").strip()
        decay_str, decay_err = decay_estimate(alt)

        yr = (r.get("LAUNCH_DATE") or "")[:4]
        dec = f"{yr[:3]}0s" if yr.isdigit() and len(yr) == 4 else "Unknown"
        is_a2 = ("A2" in (r.get("A_REGIMES") or "")) or (alt < 420.0 and t_nom < 0.65)
        decades[dec]["total"] += 1
        decades[dec]["sum_t"] += t_nom
        if is_a2:
            decades[dec]["a2"] += 1
            if len(temporal_records) < 120:
                temporal_records.append({
                    "norad": r.get("NORAD_CAT_ID", ""), "name": r.get("OBJECT_NAME", ""),
                    "owner": owner, "launch": r.get("LAUNCH_DATE", "N/A"),
                    "alt": round(alt, 1), "t_nom": round(t_nom, 6),
                    "regime": r.get("A_PRIMARY") or "A2-TRANSITION",
                    "decay": f"{decay_str} ({decay_err})",
                    "note": "Re-entry corridor (<420 km): releases clean orbital slot upon decay." if alt < 420.0 else "Attenuated tension regime A2."
                })

        if t_nom >= 0.85:
            missing_list = []
            k_p = "BLOCK" if (alt < 250 or alt > 1400) else ("UNKNOWN" if u_val > 0.45 else "ALLOW")
            if k_p == "BLOCK": missing_list.append(f"Altitude {alt:.0f} km outside ADR envelope (250–1400 km)")
            if k_p == "UNKNOWN": missing_list.append(f"High orbit uncertainty U={u_val:.2f} (>0.45)")

            k_l = "BLOCK" if owner in ("TBD", "UNK", "") else "UNKNOWN"
            if k_l == "BLOCK": missing_list.append("Unregistered/unknown State of Registry")
            else: missing_list.append(f"Explicit Art. VIII consent from '{owner}'")

            k_m = "BLOCK" if is_act else "ALLOW"
            if k_m == "BLOCK": missing_list.append("Protected active payload (+)")

            if gp_age < 0:
                k_c = "UNKNOWN"
                missing_list.append("TLE epoch age omitted in snapshot")
            elif gp_age > 3.0:
                k_c = "UNKNOWN"
                missing_list.append(f"Stale ephemeris (TLE age {gp_age:.1f}d > 3d)")
            else:
                k_c = "ALLOW"

            st = [k_p, k_l, k_m, k_c]
            kf = "BLOCK" if "BLOCK" in st else ("UNKNOWN" if "UNKNOWN" in st else "ALLOW")
            all_high_tension.append({
                "norad": r.get("NORAD_CAT_ID", ""), "name": r.get("OBJECT_NAME", ""),
                "owner": owner, "type": r.get("OBJECT_TYPE", "UNK"),
                "alt": round(alt, 1), "regime": r.get("A_PRIMARY", "N/A"),
                "t_nom": round(t_nom, 6), "u": round(u_val, 3),
                "gp_age": round(gp_age, 2) if gp_age >= 0 else None,
                "k_p": k_p, "k_l": k_l, "k_m": k_m, "k_c": k_c, "k_final": kf,
                "missing": " | ".join(missing_list),
                "decay": f"{decay_str} ({decay_err})", "is_hyp": False
            })

all_high_tension.sort(key=lambda x: x["t_nom"], reverse=True)
gov_records.extend(all_high_tension[:248])

corridors = []
for b in range(200, 2000, 100):
    tot_b = alt_bins[b]["active"] + alt_bins[b]["debris"]
    status = "CLEAN CORRIDOR (Low Density)" if tot_b < 400 else ("MODERATE USE" if tot_b < 1800 else "CONGESTED SHELL")
    corridors.append({"band": f"{b}–{b+100} km", "active": alt_bins[b]["active"], "debris": alt_bins[b]["debris"], "total": tot_b, "status": status})

top_ops = [{"operator": k, "count": v, "pct": round(v / total_leo * 100, 2)} for k, v in operators.most_common(12)]
dec_list = [{"decade": k, "total": v["total"], "a2": v["a2"], "avg_t": round(v["sum_t"]/v["total"], 4)} for k, v in sorted(decades.items()) if k != "Unknown"]

bundle = {
    "meta": {"total_leo": total_leo, "active": active_count, "debris_rb": debris_rb_count, "source_sha256": input_sha},
    "gov_records": gov_records,
    "operators": top_ops,
    "corridors": corridors,
    "decades": dec_list,
    "temporal_records": temporal_records
}
bundle["meta"]["bundle_sha256"] = hashlib.sha256(json.dumps(bundle, sort_keys=True).encode()).hexdigest()
Path("odi_web_bundle.json").write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")

with Path("odi_open_governance_dataset.csv").open("w", newline="", encoding="utf-8") as cf:
    w = csv.writer(cf)
    w.writerow(["NORAD_ID", "NAME", "OWNER", "TYPE", "ALT_KM", "REGIME", "T_NOMINAL", "UNCERTAINTY_U", "K_FINAL", "MISSING_EVIDENCE", "DECAY_ESTIMATE"])
    for x in gov_records:
        w.writerow([x["norad"], x["name"], x["owner"], x["type"], x["alt"], x["regime"], x["t_nom"], x["u"], x["k_final"], x["missing"], x["decay"]])

print(f"BUNDLE LISTO: {total_leo} objetos LEO ({active_count} activos, {debris_rb_count} desechos/cohetes).")
