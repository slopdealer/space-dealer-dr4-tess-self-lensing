"""Standalone zero-dependency verifier for AS-008 (Gaia DR4 x 8-Yr TESS Self-Lensing Census)."""
import csv, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
REQ = [
    "README.md", "LICENSE", "CITATION.cff", ".zenodo.json",
    "dr4_tess_self_lensing_census_summary.json",
    "dr4_tess_plato_self_lensing_ephemerides_375.csv",
    "level3_gauntlet_22_kills.csv",
    "fig1_dr4_tess_census_eb_and_limits.png",
    "fig2_hall_of_fame_kills.png",
    "fig3_benchmark_recovery_and_completeness.png",
    "fig4_gauntlet_kill_matrix.png",
]
FORBIDDEN = ["H:\\Projects", "C:\\Users", "/opt/zkgolf", "AstroCore", "AstroGuard", "Shovel", "#86C", "\u2014"]

errors = []
checks = 0
def check(cond, msg):
    global checks
    if cond:
        checks += 1; print(f"[PASS] {msg}")
    else:
        errors.append(msg); print(f"[FAIL] {msg}")

for fn in REQ:
    p = HERE / fn
    check(p.is_file() and p.stat().st_size > 0, f"Required file present: {fn}")

data = json.loads((HERE / "dr4_tess_self_lensing_census_summary.json").read_text(encoding="utf-8"))
eph = list(csv.DictReader((HERE / "dr4_tess_plato_self_lensing_ephemerides_375.csv").open(encoding="utf-8")))
kills = list(csv.DictReader((HERE / "level3_gauntlet_22_kills.csv").open(encoding="utf-8")))

check(len(eph) == 375, f"375-star TESS/PLATO ephemeris catalog exact (got {len(eph)})")
check(len(kills) == 22, f"22-candidate Level-3 kill matrix exact (got {len(kills)})")
check(all(r["final_verdict"] == "KILLED_GAUNTLET" and int(r["n_kills"]) >= 2 for r in kills), "0/21 SL and 0/1 null-control survived (all 22/22 killed with >=2 kills)")
check(data["step5_live_scan"]["n_unique_sl_stars_scanned"] == 344, "344 unique dark-companion stars scanned in TESS")
eb = data["step5d_population_and_ephemeris"]["luminous_eb_ephemeris_validation"]
check(eb["n_deep_eb_stars"] == 117 and eb["n_missed_by_dr4_veb"] == 114, "117 deep EBs verified; 114/117 (97.4%) missed by DR4 vari_eclipsing_binary")

hits = []
for f in [q for q in HERE.rglob("*") if ".git" not in q.parts]:
    if f.is_file() and f.suffix.lower() in (".md", ".json", ".csv", ".cff", ".py") and f.name != pathlib.Path(__file__).name:
        txt = f.read_text(encoding="utf-8")
        for bad in FORBIDDEN:
            if bad in txt:
                hits.append((f.name, bad))
check(len(hits) == 0, f"Public path & codename hygiene scan (hits={hits})")

total_mb = sum(f.stat().st_size for f in [q for q in HERE.rglob("*") if ".git" not in q.parts] if f.is_file()) / (1024 * 1024)
check(total_mb < 6.0, f"Bundle size < 6 MB ({total_mb:.2f} MB)")

print(f"Checks passed: {checks} | Errors: {len(errors)}")
print(f"OVERALL_PASS: {len(errors) == 0} | Errors: {len(errors)}")
sys.exit(0 if not errors else 1)
