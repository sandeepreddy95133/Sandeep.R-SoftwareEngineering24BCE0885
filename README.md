# Sandeep.R-SoftwareEngineering24BCE0885

**Course:** BCSE301P Software Engineering Lab  
**Faculty:** Prof. Anil Kumar K, SCOPE, VIT Vellore  
**Student:** Sandeep.R (24BCE0885)  
**Selected Process Model:** Feature-Driven Development (FDD)

## Project Summary
Blood Donor Network is a web and mobile application that connects hospitals and blood banks with nearby eligible blood donors during emergencies using automated blood-group matching and SMS alerts.

## Team & Roles
| Role | Name | Reg. No. |
| :--- | :--- | :--- |
| Product Owner | Sandeep.R | 24BCE0885 |
| Chief Architect | Sandeep.R | 24BCE0885 |
| Quality Lead | Sandeep.R | 24BCE0885 |
| Build & Repo Owner | Sandeep.R | 24BCE0885 |

## Repository Structure
- `docs/` – Experiment reports, process model matrix, sample datasets, backlog, WBS, ERD, DFD, UML diagrams, and test artifacts (Exp 1–10)
  - `docs/exp01-process-model/` – Experiment 1 report (`exp1-process-model.md`), weighted decision matrix (`exp1-decision-matrix.xlsx`), score comparison chart (`weighted-score-comparison.png`), product backlog (`product-backlog.md`), and sample datasets (`datasets/`)
  - `docs/exp02-wbs/` – Experiment 2 report (`exp2-wbs-estimation.md`), WBS & system flowcharts (`.drawio` + PNGs), dictionary (`exp2-wbs-dictionary.md`), COCOMO/PERT workbook (`exp2-estimation.xlsx`), ProjectLibre `.pod` & `.xml` schedules (`blood-donor-schedule.pod`, `blood-donor-schedule.xml`), Gantt PDF (`blood-donor-gantt.pdf`), and ProjectLibre views (`pl-*.png`)
- `src/` – Application source code (`src/blood_matching.py`: ABO/Rh compatibility, 90-day eligibility, radius matching, and phone masking)
- `tests/` – Automated unit tests (`tests/test_blood_matching.py`)
- `.github/workflows/` – GitHub Actions CI pipeline (`ci.yml`)
