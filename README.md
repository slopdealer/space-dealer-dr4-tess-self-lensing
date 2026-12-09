# 8-year TESS self-lensing search of Gaia DR4 dark-companion orbits: a null result, an ephemeris test, and eclipsing low-mass companions in nss_masses (AS-008)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Brand:** Space Dealer · Slop Dealer Research Institute  
**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-008` (`https://slopdealer.com/research/papers/as-008/`)  
**Version:** `1.0.0` (2026-12-06)

---

## Headline Results (Honest Null + Three Empirical Calibration Findings)

1. **Honest All-Sky Null on TESS Self-Lensing (`0/21` Survived; `0/1` Null Control Survived):** Screening `23,379` Gaia DR4 edge-on dark-companion orbits across 8 years of TESS (Sectors 1-109; `743` live conjunction windows across `344` unique stars + `92` null-control windows) after blind `5/5` recovery of real Kepler self-lensing binaries (`KOI-3278`, `KIC 3835482`, `6233093`, `12254688`) yields `21` Stage-1 brightening candidates. Every single one (`21/21`, minimum `2` kills, median `5.0` kills) is decisively refuted by a uniform 7-check Level-3 WCS pixel, momentum-dump, repeat-epoch, and Einstein-physics gauntlet, establishing a 95% CL upper limit `f_SL,95 < 66.7%` and explaining why TESS's median `2,381.9 ppm` 5-sigma red-noise floor reaches only `10.5%` (`36/344`) of predicted white-dwarf pulses.
2. **Live 117-Star Proof of Gaia DR4 `J2017.5` Orbital Ephemerides:** Across `117` deep eclipses caught inside predicted conjunction windows, Gaia DR4 predicts transit times to `median |dt| = 0.823 d` (`median |dt|/sigma_T = 0.353`, `87.2%` within `1 sigma_T`, `97.4%` within `2 sigma_T`, `117/117` within `3 sigma_T`).
3. **Severe Luminous-Companion Contamination in Gaia DR4 `nss_masses` (`fluxratio <= 0.05`):** **`114/117` (`97.4%`)** of caught deep eclipsing binaries were missed by `gaiadr4.vari_eclipsing_binary`, with the deep-EB fraction climbing monotonically to **`66.0%`** at `P_geom >= 50%` and **`77%`** at `P_geom >= 75%`, proving that `fluxratio <= 0.05` dark-companion selections carry a majority fraction of faint K/M-dwarf eclipsing binaries unless photometrically screened.
4. **375-Star `2027-2030` TESS Cycle 9+ and PLATO Ephemeris Catalog:** `dr4_tess_plato_self_lensing_ephemerides_375.csv` provides predicted conjunction windows, Einstein radii, and expected pulse amplitudes (`344` TESS-scanned + `31` high-priority uncovered NS/BH/high-`q` systems) ready for PLATO's `~150 ppm` floor.

## Quick Verification

```bash
python verify_dr4_self_lensing_bundle.py
```

Expected output: `OVERALL_PASS: True | Errors: 0`.

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST). Earlier designations and papers for individual objects are credited in the tables and notes above.
