# VEHICLE-OD: Open Governance Explorer, Clean Corridors & 2035–2100 Scenario Suite

[![DOI](https://shields.io)](https://doi.org)
[![License: MIT](https://shields.io)](https://opensource.org)
[![Live 3D Platform](https://shields.io)](https://vehiclesystemslab.com)

**VEHICLE-OD** (*Orbital Debris Open Data & Governance Layer*) is the public-interest, open-source governance and scenario modeling extension of the peer-reviewed **VEHICLE-ODI** architecture (*Frontiers in Space Technologies*, 2026).

> **Note on Repository Structure:**  
> * **Frozen Scientific Baseline (`v1.0.4`):** Preserved unmodified at [vehiclesystemslab/VEHICLE-ODI](https://github.com) for peer-review and Zenodo archival reproducibility.  
> * **Open Governance & Civic Data Suite (This Repository — `VEHICLE-OD`):** Implements Layer 5 Governed Admissibility (`P_K`), Layer 6 Clean Orbital Corridors, and the 2035–2100 Future Sky Scenario Explorer.

## Live Interactive 3D Deployment & Open Data
* **UN Policy Record (UNOOSA LTS Repository):** [Orbital responsibility and preservation of the Earth-space environment](https://unoosa.org) (Published Dec 15, 2026)
* **Live 3D Orbital & Governance Platform:** https://vehiclesystemslab.com/vehicle-odi.html
* **Archived v1.0 Active-Only Map:** https://vehiclesystemslab.com/vehicle-odi-v1-legacy.html
* **Downloadable Open Dataset:** `odi_open_governance_dataset.csv` (250 top high-tension LEO objects audited with SHA-256 verification and orbital decay estimates)

## Reproducibility
1. Place the frozen `Core 2.0` SATCAT output (`odi_v2_objects.csv`) in the working path.
2. Run `python build_bundle.py` to compute the SHA-256 sealed governance bundle (`odi_web_bundle.json`) and open CSV dataset (`odi_open_governance_dataset.csv`).
3. Run `python build_odi_live_suite.py` to generate the self-contained 3D WebGL HTML suite.

## Citation
Borda Milan R (2026) *VEHICLE-ODI: a relational decision architecture for orbital debris prioritization*. Front. Space Technol. 7:1875541. `doi: 10.3389/frspt.2026.1875541`

