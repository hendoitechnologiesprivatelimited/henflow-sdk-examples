# henflow-sdk-examples

Official public examples for the **HENFLOW** SDK — aerodynamic CFD screening (panel → viscous → Euler → NS, plus 3-D wing).

- Python: pip install henflow==0.1.2
- JavaScript / TypeScript: 
pm install @hendoi/henflow@0.1.8
- Product: [henflow.hendoi.com](https://henflow.hendoi.com)
- API docs: [api.hendoi.com](https://api.hendoi.com)

## Create an account and API key

1. Register / sign in at [hendoi.com/login](https://hendoi.com/login)
2. Open the HENFLOW console → Developers
3. Create an API key (hfwk_…) and set HENFLOW_API_KEY in a local .env (from .env.example)
4. Track spend with Client().usage() — respect plan compute credits

Never commit real keys. Live calls consume subscription usage meters.

## Screening disclaimer

Examples are for **early design screening** and SDK integration only. They are **not**
certification-grade CFD, FEA, or loads analysis. Read payload Trust / HOLD signals
(holdCodes, decisionGate) before design decisions.

## Numbered Python starters

| Script | Level | Verified method |
|--------|-------|-----------------|
| python/01_basic_airfoil_cfd.py | Beginner | cfd_2d_panel |
| python/02_viscous_cfd.py | Beginner | cfd_2d_viscous |
| python/03_euler_cfd.py | Intermediate | cfd_2d_euler |
| python/04_ns_sa_cfd.py | Intermediate | cfd_2d_ns_sa |
| python/05_ns_sst_cfd.py | Advanced | cfd_2d_ns_sst |
| python/06_wing_3d_cfd.py | Advanced | cfd_3d_ns_wing |

Additional method demos live under python/examples/, javascript/examples/, and 	ypescript/examples/.

## Layout

| Path | Purpose |
|------|---------|
| python/ | Numbered starters + examples/ + 
equirements.txt |
| javascript/ | ESM .mjs samples |
| 	ypescript/ | TypeScript samples |
| 
otebooks/ | Jupyter research / teaching notebooks |
| datasets/ | Sample engineering inputs |
| 
esults/ | Local JSON/CSV/plots (gitignored except README) |
| 	ests/ | Offline pytest (mocked HTTP) |
| docs/ | Getting started, authentication, troubleshooting |

## Verified Python surface used here

create_project, cfd_2d_panel, cfd_2d_viscous, cfd_2d_euler, cfd_2d_ns_sa, cfd_2d_ns_sst, cfd_3d_ns_wing, usage, methods

## Live vs offline

- Default pytest uses **offline mocks** (no API key).
- Live runs: .env with HENFLOW_API_KEY, then LIVE_API=1 only when you intend to spend credits.

## Quick start

`ash
cd python
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python 01_basic_airfoil_cfd.py
`

## License

Example code is MIT-licensed (see LICENSE). HENDOI product software, solvers, and APIs
remain proprietary. Examples demonstrate public SDK clients only.

## HENDOI TECHNOLOGIES PRIVATE LIMITED

| | |
|---|---|
| **Company** | HENDOI TECHNOLOGIES PRIVATE LIMITED |
| **Website** | https://hendoi.com |
| **API docs** | https://api.hendoi.com |
| **Support** | support@hendoi.com |
| **Phone / WhatsApp** | +91-9677261485 |
