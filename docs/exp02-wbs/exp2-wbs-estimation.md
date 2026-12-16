# Experiment 2: Work Breakdown Structure and Estimation

| Item | Details |
| :--- | :--- |
| **Course** | BCSE301P Software Engineering Lab |
| **Faculty** | Prof Anil Kumar K, SCOPE, VIT Vellore |
| **Experiment** | 2 of 10 (Lab Sessions 2 & 3) |
| **Date** | 16 December 2026 |
| **Project** | Blood Donor Network |
| **Process Model** | Feature-Driven Development (FDD) *(from Experiment 1)* |
| **Name** | Sandeep.R |
| **Reg No** | 24BCE0885 |
| **Repository** | https://github.com/sandeepreddy95133/Sandeep.R-SoftwareEngineering24BCE0885 |
| **Tag** | `exp2-final` |

---

## Aim
To decompose the Blood Donor Network project into a Work Breakdown Structure (WBS) using four perspectives—product-based, process-based, geographic-based, and role-based—and to estimate project effort, duration, staffing, and cost using Basic COCOMO and three-point PERT estimation, producing a dependency schedule, critical path, and resource plan.

## Tools Used
1. **draw.io / Diagrams.net (Schema v24.7.0)** – Product-based WBS tree (`blood-donor-wbs-product.drawio`).
2. **Microsoft Excel – Microsoft 365 (Version 2411)** – COCOMO and PERT calculation workbook (`exp2-estimation.xlsx`).
3. **ProjectLibre-Compatible MSPDI XML & Python 3.10.11 (Matplotlib 3.10.9)** – Schedule export (`blood-donor-schedule.xml`), vector Gantt PDF (`blood-donor-gantt.pdf`), critical path network, and resource histogram.
4. **Microsoft Word – Microsoft 365 (Version 2411)** – Final lab report preparation.
5. **Git (Version 2.54.0) & GitHub** – Version control and release tagging (`exp2-final`).

## Expected Outcomes
After completing this experiment, we can:
- Build a three-level WBS that follows the 100% rule and ends in estimable work packages (8–80 hours each).
- Organize the same project scope through four complementary WBS lenses: product, process, geographic, and role-based.
- Estimate macro-level effort, duration, staffing, and cost with Basic COCOMO (organic mode) and task-level duration with three-point PERT.
- Construct a Gantt chart with finish-to-start dependencies, FDD cycle milestones, baseline bars, critical path analysis, and leveled resource assignments.

## Brief Theory
A Work Breakdown Structure (WBS) decomposes a software project's full scope into smaller, manageable deliverables until reaching leaf nodes called **work packages**. A well-structured work package has a clear deliverable, a single owner, and typically takes between 8 and 80 hours of work. The guiding principle behind any WBS is the **100% rule**: at every level, the child elements must capture 100% of the parent's scope—neither leaving out required work nor adding out-of-scope features. The same set of work packages can be grouped by product components (matching system architecture), lifecycle/process phases, geographic sites, or team roles depending on whether architecture, timeline, location, or accountability is the focus.

Once work packages are defined, teams estimate project size and schedule at two levels. At the macro level, **Basic COCOMO (Organic Mode)** estimates overall effort $E = 2.4 \times (\text{KLOC})^{1.05}$ person-months, calendar duration $D = 2.5 \times E^{0.38}$ months, average staffing $E / D$, and total cost using an explicit monthly cost assumption. At the task level, **Three-Point (PERT) Estimation** combines Optimistic ($O$), Most Likely ($M$), and Pessimistic ($P$) estimates into an expected duration $T_e = (O + 4M + P)/6$ and standard deviation $\sigma = (P - O)/6$. Linking tasks with finish-to-start dependencies in a schedule reveals the **Critical Path**—the longest sequence of zero-slack tasks that fixes minimum project duration—and shows where non-critical tasks have slack that can be shifted during resource leveling.

## Procedure Followed (Including Deviations)
1. Listed all 12 user stories (`US-01` to `US-12`) from Experiment 1's `product-backlog.md` along with modeling, testing, and cycle review work to cover 100% of project scope.
2. Constructed a 3-level **Product-Based WBS** in `blood-donor-wbs-product.drawio` with 6 Level-1 deliverables and 15 work packages (`1.1` through `6.3`), verifying the 100% rule and 8–80 hour sizing at every branch.
3. Re-arranged the exact same 15 work packages into **Process-Based (FDD)**, **Geographic-Based** (Vellore, Chennai, and Cloud), and **Role-Based** views, and documented 8 key work packages in `exp2-wbs-dictionary.md`.
4. Applied Basic COCOMO (organic mode) for an estimated `5.5 KLOC` system size and computed PERT $T_e$, $\sigma$, hours, and CPM forward/backward pass values in `exp2-estimation.xlsx`.
5. *Tooling deviation:* Because ProjectLibre desktop was not installed in this workstation environment, we generated a standard ProjectLibre-importable MSPDI schedule (`blood-donor-schedule.xml`), computed exact CPM/leveling dates in Python, and exported the Gantt chart (`blood-donor-gantt.pdf` and `gantt-chart.png`), network diagram, and resource histogram with baseline and milestone markers.

![Experiment 2 WBS, Estimation & Scheduling Flowchart](exp2-workflow-flowchart.png)

---

## 1. Deliverables Mapped from Experiment 1
All 15 work packages trace directly to the Experiment 1 scope and `product-backlog.md` (`US-01` through `US-12`), keeping blood inventory accounting, online payments, and medical diagnosis excluded:
- **Donor Management (`1.1–1.3`):** `US-01` registration, `US-02` availability & 90-day eligibility, `US-03` travel radius.
- **Urgent Blood Requests (`2.1–2.2`):** `US-04` request submission, `US-05` blood bank dashboard & filtering.
- **Matching & Eligibility (`3.1–3.2`):** `US-06` ABO/Rh compatibility & eligibility engine, `US-07` dynamic radius expansion.
- **SMS Alerts & Workflow (`4.1–4.2`):** `US-08` SMS alert & response link, `US-09` acceptance & completion tracking.
- **Admin, Privacy & Audit (`5.1–5.3`):** `US-10` account verification, `US-11` phone masking, `US-12` audit log & CSV export.
- **Project Mgmt, Modeling & QA (`6.1–6.3`):** Overall FDD domain model & UML diagrams (Exp 1–8), automated tests (Exp 9–10), cycle reviews & deployment.

---

## 2. Four WBS Views (100% Scope Equivalence)

### 2.1 Product-Based WBS (Primary 3-Level View)
![Product-Based WBS](wbs-product-view.png)

### 2.2 Process, Geographic, and Role-Based Views
The exact same 15 work packages are reorganized across all four perspectives below (full breakdown in `exp2-wbs-dictionary.md`):

| WBS Perspective | Level-1 Organization | Work Package Mapping |
| :--- | :--- | :--- |
| **Product-Based** | `1` Donor Mgmt · `2` Urgent Requests · `3` Matching Engine · `4` SMS & Workflow · `5` Admin & Privacy · `6` Project Mgmt & QA | `1`: `1.1–1.3`; `2`: `2.1–2.2`; `3`: `3.1–3.2`; `4`: `4.1–4.2`; `5`: `5.1–5.3`; `6`: `6.1–6.3` |
| **Process-Based (FDD)** | `1` Overall Domain Model · `2` Feature List & Req · `3` Design by Feature · `4` Build by Feature · `5` Testing & Privacy · `6` Reviews & Deploy | `1`: `6.1`; `2`: `5.1, 1.1`; `3`: `1.2, 2.1, 3.1, 5.2`; `4`: `1.3, 2.2, 3.2, 4.1, 4.2, 5.3`; `5`: `6.2`; `6`: `6.3` |
| **Geographic-Based** | `1` Vellore Site (Backend, DB, Core Logic) · `2` Chennai Site (Web/Mobile UI & QA) · `3` Cloud Infrastructure (SMS & Hosting) | `1` Vellore: `1.1, 1.2, 2.1, 3.1, 3.2, 5.1, 6.1`; `2` Chennai: `1.3, 2.2, 4.2, 5.2, 5.3, 6.2`; `3` Cloud: `4.1, 6.3` |
| **Role-Based** | `1` Product Owner · `2` Chief Architect · `3` Feature Developers · `4` Quality & Build Lead | `1` PO: `5.1, 6.3`; `2` Architect: `6.1, 3.1, 3.2`; `3` Developers: `1.1, 1.2, 1.3, 2.1, 4.1, 4.2`; `4` QA Lead: `2.2, 5.2, 5.3, 6.2` |

![Four WBS Perspectives](wbs-four-views.png)

---

## 3. WBS Dictionary (Key Work Packages)
*(Full 8-entry dictionary saved in `docs/exp02-wbs/exp2-wbs-dictionary.md`.)*

| WBS ID | Work Package | Description | Deliverable | Owner | Acceptance Criterion |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `1.1` | Donor registration & validation | Signup capturing blood group, age, weight, and pincode with validation. | Donor API & UI form | Feature Dev (`Sandeep.R`) | Rejects age < 18, weight < 50 kg, or invalid blood group; persists valid donor record. |
| `1.2` | Availability & 90-day eligibility | Toggle donor availability and enforce 90-day post-donation cooldown. | Eligibility service | Feature Dev (`Sandeep.R`) | Donors within 90 days of `last_donation_date` are auto-marked ineligible. |
| `2.1` | Urgent blood request submission | Verified hospitals submit requests with group, units, and urgency. | Request API & tracker | Feature Dev (`Sandeep.R`) | Assigns unique `REQ-xxxx` ID, timestamp, and defaults status to `Open`. |
| `3.1` | ABO/Rh & eligibility matching engine | Match open requests with compatible, eligible donors inside radius. | Matching module & tests | Chief Architect (`Sandeep.R`) | Passes 100% ABO/Rh compatibility and 90-day rules on `sample_donors.csv`. |
| `3.2` | Dynamic radius expansion engine | Expand search radius (`10 -> 20 -> 35 km`) when < 3 eligible donors match. | Escalation scheduler | Chief Architect (`Sandeep.R`) | Widens search radius automatically after 15 min without 3 acceptances. |
| `4.1` | SMS gateway & one-tap response | Dispatch alert with hospital, blood group, and accept/decline link. | SMS adapter + mock logger | Feature Dev (`Sandeep.R`) | Logs delivery status, timestamp, and donor `Accepted`/`Declined` response. |
| `5.2` | Donor phone masking & privacy | Mask donor phone numbers from hospital staff until donor accepts. | Privacy middleware & RBAC | Quality Lead (`Sandeep.R`) | Donor contact stays hidden in API and UI before acceptance. |
| `6.2` | Unit, acceptance & Selenium UI tests | Automated tests covering matching rules, privacy checks, and UI flows. | Test suite & test report | Quality Lead (`Sandeep.R`) | All test suites pass with zero critical privacy or matching failures. |

---

## 4. Basic COCOMO Estimation (Organic Mode)
Blood Donor Network is a small-team, familiar web/mobile application estimated at **5.5 KLOC** (~5,500 lines of code across donor/hospital APIs, matching logic, mock SMS adapter, and UI):

- **Effort ($E$):** $E = 2.4 \times (5.5)^{1.05} = 2.4 \times 5.9875 = \mathbf{14.37\text{ person-months}}$
- **Duration ($D$):** $D = 2.5 \times (14.37)^{0.38} = 2.5 \times 2.7536 = \mathbf{6.88\text{ months}}$
- **Average Staff:** $\text{Staff} = E / D = 14.37 / 6.88 = \mathbf{2.09\text{ full-time people}}$ (approx. 2–3 developers, matching our 4-role student team working part-time).
- **Cost Assumption & Estimate:** Assuming **₹55,000 per person-month** (entry-level Indian software team rate),
  $$\text{Total Cost} = 14.37 \times ₹55,000 = \mathbf{₹7,90,596}\;(\approx \mathbf{₹7.91\text{ lakh}}).$$

*(Note: COCOMO reflects a full production-grade build over ~6.9 months; for our scoped semester prototype using synthetic datasets and a mock SMS gateway, our PERT schedule below completes all 15 work packages in 38.6 working days across 4 FDD cycles.)*

![Basic COCOMO Estimation Sheet](cocomo-sheet.png)

---

## 5. Three-Point (PERT) Estimation, Schedule & Critical Path
Using $T_e = (O + 4M + P)/6$ (rounded to 0.1 days), $\sigma = (P - O)/6$, and an 8-hour workday (`Hours = Te × 8`), every work package fits cleanly within the **16.0–45.6 hour** range (inside the 8–80 hour WBS rule):

| WBS ID | Work Package | Predecessors | O (d) | M (d) | P (d) | Te (d) | $\sigma$ (d) | Hours | ES | EF | LS | LF | Slack | Critical? |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1.1` | Donor registration & validation | `6.1` | 2 | 3 | 5 | 3.2 | 0.50 | 25.6 | 4.2 | 7.4 | 4.2 | 7.4 | 0.0 | **Yes** |
| `1.2` | Availability & 90-day eligibility | `1.1` | 1 | 2 | 4 | 2.2 | 0.50 | 17.6 | 7.4 | 9.6 | 7.4 | 9.6 | 0.0 | **Yes** |
| `1.3` | Preferred travel radius config | `1.1` | 1 | 2 | 3 | 2.0 | 0.33 | 16.0 | 7.4 | 9.4 | 12.8 | 14.8 | 5.4 | No |
| `2.1` | Urgent blood request submission | `6.1` | 2 | 3 | 6 | 3.3 | 0.67 | 26.4 | 4.2 | 7.5 | 6.3 | 9.6 | 2.1 | No |
| `2.2` | Blood bank dashboard & filters | `2.1` | 2 | 3 | 5 | 3.2 | 0.50 | 25.6 | 7.5 | 10.7 | 27.0 | 30.2 | 19.5 | No |
| `3.1` | ABO/Rh & eligibility matching engine | `1.2, 2.1` | 3 | 5 | 8 | 5.2 | 0.83 | 41.6 | 9.6 | 14.8 | 9.6 | 14.8 | 0.0 | **Yes** |
| `3.2` | Dynamic radius expansion engine | `1.3, 3.1` | 2 | 4 | 7 | 4.2 | 0.83 | 33.6 | 14.8 | 19.0 | 14.8 | 19.0 | 0.0 | **Yes** |
| `4.1` | SMS gateway & one-tap response | `3.2` | 3 | 5 | 11 | 5.7 | 1.33 | 45.6 | 19.0 | 24.7 | 19.0 | 24.7 | 0.0 | **Yes** |
| `4.2` | Acceptance & donation completion | `4.1` | 2 | 3 | 6 | 3.3 | 0.67 | 26.4 | 24.7 | 28.0 | 24.7 | 28.0 | 0.0 | **Yes** |
| `5.1` | Hospital & blood bank approval | `6.1` | 2 | 3 | 5 | 3.2 | 0.50 | 25.6 | 4.2 | 7.4 | 23.0 | 26.2 | 18.8 | No |
| `5.2` | Donor phone masking & privacy | `4.1, 5.1` | 2 | 4 | 6 | 4.0 | 0.67 | 32.0 | 24.7 | 28.7 | 26.2 | 30.2 | 1.5 | No |
| `5.3` | Audit logs & CSV summary export | `4.2` | 1 | 2 | 4 | 2.2 | 0.50 | 17.6 | 28.0 | 30.2 | 28.0 | 30.2 | 0.0 | **Yes** |
| `6.1` | FDD domain model, WBS & UML baseline | — | 3 | 4 | 6 | 4.2 | 0.50 | 33.6 | 0.0 | 4.2 | 0.0 | 4.2 | 0.0 | **Yes** |
| `6.2` | Unit, acceptance & Selenium UI tests | `2.2, 4.2, 5.2, 5.3` | 3 | 5 | 8 | 5.2 | 0.83 | 41.6 | 30.2 | 35.4 | 30.2 | 35.4 | 0.0 | **Yes** |
| `6.3` | FDD cycle reviews & deployment | `6.2` | 2 | 3 | 5 | 3.2 | 0.50 | 25.6 | 35.4 | 38.6 | 35.4 | 38.6 | 0.0 | **Yes** |
| **Total** | **15 Work Packages** | | **31** | **50** | **89** | **54.3** | | **434.4** | | **38.6** | | | | **10 Critical** |

- **Critical Path:** `6.1 -> 1.1 -> 1.2 -> 3.1 -> 3.2 -> 4.1 -> 4.2 -> 5.3 -> 6.2 -> 6.3`
- **Minimum Project Duration:** **38.6 working days** (~7.7 weeks across 4 FDD cycles, with Cycle Milestones at Day `0.0`, `9.6`, `19.0`, `30.2`, and `38.6`).
- **Resource Leveling:** Without leveling, Days 5–9 hit 3 concurrent tasks (`1.2`, `1.3`, `2.1`, `5.1` overlapping). Shifting non-critical tasks `1.3` (slack `5.4d` -> Day `9.6`), `5.1` (slack `18.8d` -> Day `15.0`), and `2.2` (slack `19.5d` -> Day `19.0`) eliminates all peaks above 2 concurrent tracks without delaying the 38.6-day finish.

![PERT & CPM Schedule Sheet](pert-schedule-sheet.png)

![Gantt Chart and Critical Path](gantt-chart.png)

![PERT/CPM Network Diagram](network-critical-path.png)

![Resource Histogram Before and After Leveling](resource-histogram.png)

---

## 6. Consistency Check Against Earlier Experiments
Checked against Experiment 1 (`exp1-process-model.md`, `product-backlog.md`, and `datasets/`):
- **Backlog Traceability:** Every user story `US-01` through `US-12` maps directly to a leaf work package (`1.1` to `5.3`).
- **Process Alignment:** FDD roles (`Product Owner`, `Chief Architect`, `Feature Developers`, `Quality Lead`) and Cycle 0–4 structure from Experiment 1 match the Role-Based WBS and Gantt milestones (`M0`–`M4`).
- **Scope Boundaries & Datasets:** Out-of-scope exclusions (blood stock accounting, payments, medical diagnosis) remain excluded; `sample_donors.csv` and `sample_blood_requests.csv` serve as acceptance criteria inputs for `3.1` and `6.2`.

## Result
We decomposed the Blood Donor Network project into 6 deliverables and 15 work packages following the 100% rule and 8–80 hour sizing (16.0–45.6 hours each), viewed across product, process, geographic, and role-based WBS perspectives alongside an 8-entry WBS dictionary. Basic COCOMO (`5.5 KLOC`, organic mode) estimated `14.37` person-months, `6.88` months duration, `2.09` staff, and `₹7,90,596` at ₹55,000/month, while task-level PERT and critical-path scheduling yielded a **38.6-day** minimum schedule (`6.1 -> 1.1 -> 1.2 -> 3.1 -> 3.2 -> 4.1 -> 4.2 -> 5.3 -> 6.2 -> 6.3`) with zero resource overload after slack-based leveling.

## Conclusion
Viewing Blood Donor Network through four WBS lenses prevented blind spots between system modules, FDD feature cycles, site responsibilities, and role ownership. Combining macro COCOMO with task-level PERT exposed where external uncertainty—specifically SMS gateway integration (`4.1`, $\sigma = 1.33\text{ d}$)—sits directly on the critical path, while showing how positive slack on UI dashboard (`2.2`) and verification (`5.1`) tasks allows clean resource leveling without extending the semester delivery timeline.

---

## Viva Questions and Answers

**1. State the 100% rule. Why does it matter?**  
The 100% rule states that the child elements at every level of a WBS must account for 100% of the work defined by their parent element—nothing left out and nothing extra added. It matters because missing work leads to surprise delays and unbudgeted effort, while adding extra items causes scope creep.

**2. What makes a good work package?**  
A good work package sits at the lowest WBS level, produces a clear verifiable deliverable, can be assigned to one accountable owner, has realistic cost/time estimates, and typically takes around 8 to 80 hours of effort so progress can be tracked cleanly.

**3. When would a geographic WBS be more useful than a product WBS?**  
A geographic WBS is more useful when teams work across different cities, campuses, or time zones (for example, backend developers in Vellore and UI/testing engineers in Chennai) and management needs to coordinate handoffs, local budgets, or site-specific deliverables rather than just software components.

**4. What are the three modes of COCOMO and how do they differ?**  
Basic COCOMO defines three modes based on project complexity and team familiarity:
- **Organic:** Small teams building familiar software in a flexible environment ($a=2.4, b=1.05$).
- **Semi-detached:** Medium-sized projects with mixed experience and moderate constraints ($a=3.0, b=1.12$).
- **Embedded:** Complex systems bound by tight hardware, regulatory, or real-time constraints ($a=3.6, b=1.20$).

**5. Why does PERT weight the most likely value by 4?**  
PERT models task duration using a beta distribution where the most likely estimate ($M$) sits near the expected peak, while optimistic ($O$) and pessimistic ($P$) values represent rarer extremes. Weighting $M$ by 4 in $(O + 4M + P)/6$ keeps the average anchored to realistic conditions while still pulling the estimate slightly toward risk when $P$ is far larger than $O$.

**6. What is the critical path, and what happens if a task on it slips?**  
The critical path is the longest chain of dependent tasks from start to finish with zero slack (`LS - ES = 0`). Because tasks on it have no buffer, any delay on a critical-path task pushes back the final project completion date day-for-day unless later tasks are crashed or fast-tracked.

**7. What is the difference between effort and duration?**  
**Effort** is the total amount of human work required to finish a task (measured in person-hours or person-months), whereas **duration** is the calendar or working time elapsed from start to finish. For example, two developers working together for 5 days spend 10 person-days of effort over a 5-day duration.

---

## References
1. Project Management Institute (PMI), *Practice Standard for Work Breakdown Structures*, 3rd Edition.
2. Barry W. Boehm, *Software Engineering Economics*, Prentice Hall (Basic COCOMO Organic Model).
3. Roger S. Pressman and Bruce R. Maxim, *Software Engineering: A Practitioner's Approach*, 9th Edition, McGraw-Hill Education (Estimation, PERT, and Scheduling).
4. Prof. Anil Kumar K, *BCSE301P Software Engineering Lab – Experiment 2 Manual: Work Breakdown Structure and Estimation*, SCOPE, VIT Vellore, December 2026.
5. draw.io / Diagrams.net Documentation (https://www.drawio.com/doc/) and ProjectLibre Documentation (https://www.projectlibre.com/).

---

## AI-Use Declaration
- **Usage Scope:** An AI assistant was used to review the 100% rule across the four WBS views, cross-check COCOMO and PERT formulas, and refine diagram layout readability.
- **Prompts & Areas Reviewed:** Checked whether all 12 backlog user stories from Experiment 1 map cleanly into 8–80 hour work packages and verified the CPM forward/backward pass and resource-leveling shifts.
- **What Was Accepted:** Adopted the 6-branch, 15-work-package grouping (`1.1–6.3`) and the layout structure for the draw.io WBS XML and MSPDI schedule XML.
- **What Was Corrected and Why:** Selected `5.5 KLOC` and the `₹55,000/person-month` assumption specifically for Blood Donor Network; adjusted PERT $(O, M, P)$ values to reflect realistic risk on SMS gateway integration (`4.1`); verified every Excel formula (`POWER`, `ROUND`, `SUM`, `MAX`) in `exp2-estimation.xlsx`; and wrote all viva answers and conclusions in our own words.

---

## Repository Link and Experiment Tag
- **GitHub Repository:** https://github.com/sandeepreddy95133/Sandeep.R-SoftwareEngineering24BCE0885
- **Experiment 2 Folder:** `docs/exp02-wbs/`
- **Report File:** `docs/exp02-wbs/exp2-wbs-estimation.md`
- **WBS Source & Dictionary:** `docs/exp02-wbs/blood-donor-wbs-product.drawio`, `docs/exp02-wbs/exp2-wbs-dictionary.md`
- **Estimation & Charts:** `docs/exp02-wbs/exp2-estimation.xlsx`, `docs/exp02-wbs/exp2-workflow-flowchart.png`, `docs/exp02-wbs/cocomo-sheet.png`, `docs/exp02-wbs/pert-schedule-sheet.png`
- **Schedule & Gantt PDF:** `docs/exp02-wbs/blood-donor-schedule.xml`, `docs/exp02-wbs/blood-donor-gantt.pdf`
- **Release Tag:** `exp2-final`
