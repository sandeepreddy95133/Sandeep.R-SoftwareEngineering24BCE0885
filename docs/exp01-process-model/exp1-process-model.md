# Experiment 1: Analysis and Identification of Suitable Process Models

| Item | Details |
| :--- | :--- |
| **Course** | BCSE301P Software Engineering Lab |
| **Faculty** | Prof Anil Kumar K, SCOPE, VIT Vellore |
| **Experiment** | 1 of 10 |
| **Date** | 15 December 2026 |
| **Project** | Blood Donor Network |
| **Name** | Sandeep.R |
| **Reg No** | 24BCE0885 |
| **Repository** | https://github.com/sandeepreddy95133/Sandeep.R-SoftwareEngineering24BCE0885 |
| **Tag** | `exp1-final` |

---

## Aim
To analyse the requirements, constraints, and domain data of the Blood Donor Network project, evaluate candidate software process models using a weighted decision matrix, and select and tailor the most suitable process model with written justification.

## Tools Used
1. **Microsoft Word – Microsoft 365 (Version 2411)** – Report preparation and formatting.
2. **Microsoft Excel – Microsoft 365 (Version 2411)** – Weighted decision matrix (`exp1-decision-matrix.xlsx`) and score calculation.
3. **Git – Version 2.54.0** – Local version control, feature branching, and release tagging (`exp1-final`).
4. **GitHub & GitHub Projects** – Remote repository hosting, pull-request workflow, and product backlog tracking.
5. **Python 3.10.11 (Matplotlib 3.10.9)** – Generating the weighted score comparison chart.

## Expected Outcomes
After completing this experiment, we can:
- Compare classical, evolutionary, and feature-centric iterative process models in the context of a real project.
- Rate key project characteristics and translate them into weighted selection criteria.
- Justify and tailor a selected process model using a formula-driven weighted decision matrix, backed by relevant datasets and an initial product backlog.

## Brief Theory
A software process model defines the sequence of activities, reviews, and deliverables a team uses to take a software system from initial requirements to deployment and maintenance. Classical models such as Waterfall and the V-Model execute phases in a strict linear order, making them dependable when requirements are fixed and regulatory traceability is mandatory, but expensive when rules evolve midway. Evolutionary models such as Incremental, Prototyping, and Spiral build the system in repeated passes so teams can gather feedback or inspect technical risks earlier. Agile and iterative models focus on short delivery cycles and working increments.

Among iterative models, **Feature-Driven Development (FDD)** is a model-driven, short-iteration agile process structured around five clear activities: *Develop an Overall Model*, *Build a Features List*, *Plan by Feature*, *Design by Feature*, and *Build by Feature*. Because FDD starts with a lightweight domain object model before breaking work into small client-valued features (each completed within one to two weeks), it bridges the gap between upfront architectural clarity and rapid iterative delivery.

Choosing the right model requires matching project realities—such as requirement stability, delivery urgency, risk exposure, team size, and documentation needs—against each model's strengths. A weighted decision matrix removes guesswork by assigning weights summing to 100 across evaluation criteria, rating each candidate from 1 to 5, and computing the weighted average `Σ(weight × rating) ÷ 100`. The model with the highest weighted score provides the best fit and can be tailored to address any remaining weak spots.

## Procedure Followed (Including Deviations)
1. Selected **Blood Donor Network** (Project 9 from the lab project list) and defined its scope, actors, and boundaries in one concise project summary.
2. Identified relevant blood-bank directory standards and created three synthetic CSV datasets (`datasets/`) to ground matching, eligibility, and urgency workflows.
3. Rated the project from 1 (low) to 5 (high) across the six standard project characteristics.
4. Shortlisted six candidate process models: five from the lab manual (Waterfall, V-Model, Incremental, Prototyping, Spiral) plus **Feature-Driven Development (FDD)**. *Deviation from the manual's worked example:* rather than selecting Scrum, we included and evaluated FDD because it is not one of the models listed in the manual and aligns directly with the UML/ERD modeling work required in Experiments 3–8.
5. Assigned criteria weights summing to 100, scored each model from 1 to 5 in Excel (`exp1-decision-matrix.xlsx`), and calculated weighted totals with `SUMPRODUCT`.
6. Selected the highest-scoring model (**FDD**, 4.25 out of 5), tailored its five-step cycle and artefacts for a 4-role student setup, and documented risk mitigations.
7. Created the initial 12-story backlog (`product-backlog.md`), committed all deliverables to GitHub, and tagged the final state as `exp1-final`.

---

## 1. Project Title, Team Members and Roles
**Project Title:** Blood Donor Network

| Role | Name (Reg. No.) | Responsibility |
| :--- | :--- | :--- |
| Product Owner | Sandeep.R (24BCE0885) | Maintains requirements, feature priorities, and scope consistency across Experiments 1–10 |
| Chief Architect | Sandeep.R (24BCE0885) | Leads domain modeling, ERD, DFD, and UML diagrams in Modelio and draw.io |
| Quality Lead | Sandeep.R (24BCE0885) | Inspects design consistency across experiments, verifies datasets, and leads testing in Exp 9 |
| Build & Repo Owner | Sandeep.R (24BCE0885) | Manages the Git workflow, pull requests, release tags, and backlog board |

## 2. Project Description
Blood Donor Network is a web and mobile application that helps hospitals and blood banks locate eligible blood donors quickly during medical emergencies. Donors register with their blood group, location pincode, availability status, and last donation date. When a hospital or blood bank raises an urgent blood request, the system filters nearby compatible donors who satisfy minimum eligibility rules and dispatches automated SMS alerts so a donor can accept or decline promptly; once the donation finishes, the hospital marks the request completed and updates the donor's donation record. Compared with manual phone calls and group messages, automated blood-group and distance matching reduces response delays in critical situations.

- **Users:** Donor, Hospital Staff, Blood Bank Coordinator, Administrator (plus an external SMS Gateway service).
- **In Scope:** Donor registration and eligibility checks, urgent blood request creation, blood-group and radius matching, SMS alert dispatch and response tracking, donation completion logs, and account administration.
- **Out of Scope:** Blood bag inventory accounting, payment processing, and clinical medical diagnosis.

### Main Actors and Responsibilities
| No. | Actor | Responsibilities in Blood Donor Network |
| :--- | :--- | :--- |
| 1 | Donor | Registers profile, updates blood group/availability/radius, and accepts or declines urgent alerts |
| 2 | Hospital | Submits urgent blood requests with required blood group, units, and urgency level, and confirms completed donations |
| 3 | Blood Bank | Monitors regional requests, verifies blood component availability, and coordinates donor matching |
| 4 | SMS Service (External) | Delivers request notifications and status confirmations to matched donors |
| 5 | Administrator | Approves hospital/blood bank accounts, enforces privacy controls, and audits system activity |

## 3. Relevant Datasets and Sample Data
To ground the matching rules, eligibility checks, and future database/testing experiments (Experiments 3, 4, and 9), we referenced real-world public standards and packaged three structured sample CSV datasets in `docs/exp01-process-model/datasets/`:

1. **Public Reference Datasets & Standards:**
   - **Open Government Data (OGD) India – Blood Bank Directory / e-RaktKosh Schema:** Provides standard attributes for registered blood banks (facility ID, district, state, category, helpline, component separation support, and available blood groups).
   - **National Blood Transfusion Council (NBTC) / WHO Donor Eligibility Rules:** Defines baseline eligibility thresholds used in our matching filter (minimum age 18 years, minimum weight 50 kg, and at least 90 days since the previous whole-blood donation).
2. **Included Repository Datasets (`docs/exp01-process-model/datasets/`):**
   - `blood_bank_directory_sample.csv` (8 records): Sample blood bank directory across Vellore, Ranipet, Tirupattur, Chennai, and Kanchipuram with helpline and component-separation metadata.
   - `sample_donors.csv` (12 records): Synthetic donor profiles (`donor_id`, `blood_group`, `city`, `pincode`, `last_donation_date`, `age_eligible`, `weight_kg`, `is_available`, `preferred_radius_km`) containing no real personal contact details.
   - `sample_blood_requests.csv` (8 records): Sample hospital blood requests (`request_id`, `hospital_name`, `required_group`, `units_required`, `urgency_level`, `pincode`, `created_at`, `status`) covering `Critical`, `High`, and `Medium` urgency cases.

## 4. Project Characteristics (Six Factors)
Each factor is rated from **1 (low)** to **5 (high)** based on the realities of the Blood Donor Network project:

| No. | Project Factor | Rating (1–5) | One-Line Reason |
| :--- | :--- | :---: | :--- |
| 1 | Requirement clarity | 4 / 5 | Core request, match, and SMS alert flows are clear, though eligibility and radius rules need refinement |
| 2 | Expected requirement change | 4 / 5 | Matching radius expansion, donor filters, and hospital approval rules are likely to change after feedback |
| 3 | Technical risk | 4 / 5 | Donor contact/health privacy leaks, wrong blood-group matches, or missed SMS alerts carry real harm |
| 4 | Need for early delivery | 5 / 5 | A working emergency matching feature provides immediate value and must fit within the semester schedule |
| 5 | Availability of users for feedback | 4 / 5 | Student donors and local hospital/blood-bank contacts can review working increments after each cycle |
| 6 | Need for formal documentation or compliance | 3 / 5 | Needs consistent ERD, DFD, and UML diagrams for Experiments 2–10 and lab evaluation, though not externally audited |

## 5. Process Models Considered
| Model | Main Idea | Suits When | Weak When |
| :--- | :--- | :--- | :--- |
| **Waterfall** | Linear sequence of requirements, design, coding, testing, and deployment | Scope is fixed and stable from day one | Requirements evolve or early demos are needed |
| **V-Model** | Waterfall with a dedicated verification/testing level paired to every design phase | Safety-critical systems requiring strict traceability | Changes occur after design sign-off |
| **Incremental** | Delivers planned, functional slices of the system in scheduled drops | Core features are known and phased rollout helps | Detailed upfront architecture is neglected |
| **Prototyping** | Builds a rapid mock-up to clarify unclear UI or workflow requirements | Users struggle to describe screens or flows upfront | Throwaway prototypes are mistaken for production code |
| **Spiral** | Iterative cycles combining planning, formal risk analysis, engineering, and evaluation | Large, high-risk systems with complex uncertainty | Small student teams without dedicated risk specialists |
| **Feature-Driven Development (FDD)** | Model-driven agile approach: builds an overall domain model first, then designs and builds client-valued features in short 1–2 week cycles | Projects needing both strong domain/UML architecture and fast iterative feature delivery | Very small 1-person scripts where domain modeling adds overhead |

## 6. Weighted Decision Matrix
### 6.1 Criteria and Weights
| Criterion | Weight | Justification |
| :--- | :---: | :--- |
| Handles changing requirements | 15 | Eligibility checks and radius-expansion rules will evolve with user testing |
| Early working release | 25 | Getting emergency blood-group matching working early brings the highest value |
| Frequent user feedback | 10 | Useful for refining alerts and hospital screens across the semester |
| Risk control | 25 | Preventing wrong blood matches, missed alerts, and donor data leaks is critical |
| Fits a 4-member student team | 15 | Process must stay lightweight with clear role ownership |
| Documentation and traceability | 10 | Consistent UML/ERD diagrams are needed across Experiments 2–10 |
| **Total** | **100** | |

### 6.2 Ratings and Weighted Scores
Ratings use a **1 (poor)** to **5 (excellent)** scale. Formula: `Weighted Score = Σ(Weight × Rating) ÷ 100`.

| Criterion | Weight | Waterfall | V-Model | Incremental | Prototyping | Spiral | FDD |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Handles changing requirements | 15 | 1 | 1 | 3 | 4 | 4 | 4 |
| Early working release | 25 | 1 | 1 | 4 | 3 | 3 | 5 |
| Frequent user feedback | 10 | 1 | 2 | 3 | 5 | 4 | 4 |
| Risk control | 25 | 2 | 4 | 3 | 2 | 5 | 4 |
| Fits a 4-member student team | 15 | 4 | 3 | 4 | 4 | 2 | 4 |
| Documentation and traceability | 10 | 5 | 5 | 3 | 2 | 4 | 4 |
| **Weighted Score (out of 5)** | **100** | **2.10** | **2.55** | **3.40** | **3.15** | **3.70** | **4.25** |
| **Rank** | | **6** | **5** | **3** | **4** | **2** | **1** |

### 6.3 Sample Calculation (FDD)
`(15×4 + 25×5 + 10×4 + 25×4 + 15×4 + 10×4) ÷ 100 = (60 + 125 + 40 + 100 + 60 + 40) ÷ 100 = 425 ÷ 100 = 4.25`

### 6.4 Ranking Summary
1. **Feature-Driven Development (FDD): 4.25** *(Selected)*
2. **Spiral:** 3.70
3. **Incremental:** 3.40
4. **Prototyping:** 3.15
5. **V-Model:** 2.55
6. **Waterfall:** 2.10

![Weighted Score Comparison of Process Models](weighted-score-comparison.png)

## 7. Selected Model and Justification
We selected **Feature-Driven Development (FDD)**, which achieved the highest weighted score of **4.25 out of 5** (ahead of Spiral at 3.70). Our reasons tied directly to Blood Donor Network are:

1. **Natural Alignment with Modeling Experiments (Exp 3–8):** FDD begins with *Develop an Overall Model* before coding starts, which directly supports building our ERD, DFD, state/activity, use-case/class, and interaction diagrams without treating documentation as an afterthought.
2. **Fast Delivery of Core Emergency Features:** FDD breaks the system into small, tangible features built in 2-week cycles, allowing us to deliver donor registration and emergency blood-group matching in the earliest feature cycles.
3. **Clear Ownership Without Heavy Ceremony:** FDD defines clear roles (Chief Architect, Domain/Product Owner, Feature Owners, Quality/Build Lead) that map cleanly to our four lab roles while avoiding heavy daily administrative overhead.
4. **Built-In Quality & Risk Inspection:** FDD includes explicit *Design by Feature* reviews and code/model inspections in every feature cycle. To strengthen risk control further (matching Spiral's strength), we add a focused 20-minute privacy and matching-accuracy risk check before each feature cycle starts.

## 8. Tailoring FDD to Our Team
| Aspect | Tailored Plan for Blood Donor Network |
| :--- | :--- |
| **Iteration Length** | 2-week feature cycles (`Cycle 0` is 1 week for overall domain model, sample datasets, risk register, and GitHub setup) |
| **FDD Cycle Plan** | **Cycle 0:** Overall domain model, datasets, backlog (`product-backlog.md`). **Cycle 1:** Donor registration & eligibility filters (`US-01` to `US-03`). **Cycle 2:** Urgent requests & blood-group/radius matching (`US-04` to `US-07`). **Cycle 3:** SMS alerts & completion workflow (`US-08` to `US-09`). **Cycle 4:** Admin verification, phone masking, testing & final demo (`US-10` to `US-12`). |
| **Ceremonies** | Feature planning (30 min per cycle), two brief 10-min progress syncs per week, *Design by Feature* peer inspection before coding, and end-of-cycle review with sample users |
| **Artefacts** | Overall Domain Model (ERD/UML), Feature List (`product-backlog.md`), Design Packages per feature, Working Increment, Risk Register, Definition of Done |
| **Documentation Rule** | Related UML/ERD/DFD diagrams in `docs/` are updated during *Design by Feature* and verified at the end of every cycle |
| **Definition of Done** | Design diagram updated, peer review passed, unit/acceptance tests passed against sample datasets, privacy check cleared, and merged to `main` via pull request |
| **Tools** | GitHub repository & GitHub Projects board, Git feature branches, Modelio/draw.io (Exp 3–8), JUnit/Selenium/JMeter (Exp 9) |

## 9. Risks of the Chosen Model and Mitigation Plan
| Risk | How We Will Reduce It |
| :--- | :--- |
| **Exposure of donor phone numbers or health details** | Run a 20-min privacy check in Cycle 0 and each cycle; mask donor contact details until request acceptance (`US-11`), and use only synthetic datasets during testing |
| **Wrong blood-group match or missed urgent alert** | Write acceptance tests for ABO/Rh compatibility and 90-day eligibility rules using `sample_donors.csv` before implementing each matching feature |
| **Upfront overall model taking too long** | Timebox *Develop an Overall Model* to Cycle 0 (1 week) and refine feature-level class/sequence details incrementally during *Design by Feature* |
| **Scope creep (inventory accounting, payments)** | Keep an explicit out-of-scope list; new features require Product Owner approval before entering `product-backlog.md` |
| **External SMS gateway downtime during testing** | Build behind an SMS interface with a mock SMS logger for testing and an in-app notification fallback |
| **Uneven work or single-point dependency** | Rotate feature ownership across cycles and track every story on the GitHub Projects board |

---

## Consistency Check Against Earlier Experiments
Not applicable for Experiment 1, as this is the opening experiment of the series. The actors, scope boundaries, sample CSV datasets, and 12-story product backlog established here form the baseline for consistency checks in Experiments 2–10.

## Result
We analysed the Blood Donor Network project across six weighted criteria, incorporated relevant blood-bank and donor datasets, and compared six software process models (Waterfall, V-Model, Incremental, Prototyping, Spiral, and Feature-Driven Development) in `exp1-decision-matrix.xlsx`. **Feature-Driven Development (FDD)** achieved the highest weighted score of **4.25 out of 5** (ahead of Spiral at 3.70), so we selected FDD and tailored it with two-week feature cycles, design-by-feature diagram updates, and cycle-level privacy/risk checks, alongside an initial 12-story product backlog committed to GitHub.

## Conclusion
Evaluating candidate process models through a weighted decision matrix gave a clear, evidence-backed choice for Blood Donor Network. Because the project demands early emergency-matching capability while also maintaining consistent ERD, DFD, and UML architecture across Experiments 2–10, Feature-Driven Development fits better than purely sequential or ceremony-heavy models. Tailoring FDD with short two-week feature cycles, synthetic dataset validation, and an explicit privacy risk review ensures that working increments stay aligned with design documentation and donor safety throughout the semester.

---

## Viva Questions and Answers

**1. Why is the waterfall model a poor fit for most web applications today?**  
Web applications rarely start with all requirements completely frozen. Users expect to see working screens early, test flows, and request changes to UI or business rules after trying the system. Because Waterfall executes each phase once in strict sequence and delivers working software only at the end, late changes become slow and costly to fix.

**2. How does the V-Model link each development phase to a test level?**  
The V-Model bends the linear Waterfall sequence into a "V" so every design stage on the left side pairs directly with a matching test stage on the right side:
- Requirements analysis → Acceptance testing
- System / High-level design → System testing
- Architecture / Low-level design → Integration testing
- Module / Unit design → Unit testing

Planning test cases alongside each design phase gives clear verification and traceability.

**3. What is the difference between incremental and iterative development?**  
In **incremental development**, the software is divided into planned parts and delivered piece by piece, where each release adds new working functionality (for example, donor registration first, then matching). In **iterative development**, an early working version is built and refined across repeated passes based on feedback until it meets user needs. Most agile processes combine both.

**4. Why is risk analysis central to the spiral model?**  
The spiral model targets large or high-uncertainty projects where a hidden flaw—such as a data leak, wrong algorithm, or unclear requirement—could derail the whole system. Each cycle of the spiral forces the team to identify the biggest technical or operational risks first and resolve them (via prototypes or checks) before committing full engineering effort.

**5. When should a prototype be thrown away rather than evolved?**  
A prototype should be thrown away when it was built quickly just to explore unclear screens or workflows using shortcuts, hardcoded data, or weak structure. Turning throwaway code into the final product creates fragile architecture and maintenance problems, so it is safer to rebuild properly once requirements are settled.

**6. Name the three Scrum roles, the five events and the three artefacts.**  
- **Three roles:** Product Owner, Scrum Master, and Developers (Development Team).
- **Five events:** Sprint, Sprint Planning, Daily Scrum, Sprint Review, and Sprint Retrospective.
- **Three artefacts:** Product Backlog, Sprint Backlog, and Increment.

**7. Which XP practices support quality, and how?**  
- **Test-Driven Development (TDD):** Writing unit tests before implementation catches bugs early and prevents regressions.
- **Pair Programming:** Continuous peer review during coding reduces logic mistakes.
- **Continuous Integration (CI):** Frequent merges with automated builds detect integration breaks immediately.
- **Refactoring & Simple Design:** Keeps code clean and easy to modify as rules change.
- **Coding Standards & Collective Ownership:** Maintains uniform style and avoids single-person bottlenecks.

**8. Can a team combine two process models? Give an example.**  
Yes. Industry and student teams routinely combine models to balance strengths and weaknesses. In our Blood Donor Network project, we use **Feature-Driven Development (FDD)** for structured domain modeling and two-week feature cycles, combined with a **Spiral-style 20-minute risk review** before each cycle to verify donor privacy and matching safety. Another common combination is **Scrum** with an upfront **Prototyping** sprint to agree on UI screens first.

---

## References
1. Roger S. Pressman and Bruce R. Maxim, *Software Engineering: A Practitioner's Approach*, 9th Edition, McGraw-Hill Education (Process Models and Feature-Driven Development).
2. Ian Sommerville, *Software Engineering*, 10th Edition, Pearson Education (Software Process Models and Risk Management).
3. Stephen R. Palmer and John M. Felsing, *A Practical Guide to Feature-Driven Development*, Prentice Hall, 2002.
4. Prof. Anil Kumar K, *BCSE301P Software Engineering Lab – Experiment 1 Manual: Analysis and Identification of Suitable Process Models*, SCOPE, VIT Vellore, December 2026.
5. Open Government Data (OGD) Platform India / e-RaktKosh Blood Bank Directory Schema, Ministry of Health and Family Welfare, Government of India.
6. National Blood Transfusion Council (NBTC) & World Health Organization (WHO), *Guidelines for Blood Donor Selection and Eligibility Criteria*.
7. Git Documentation (https://git-scm.com/doc) and GitHub Docs – Projects & Pull Requests (https://docs.github.com).

---

## AI-Use Declaration
- **Usage Scope:** An AI assistant was consulted for reviewing software process model theory, checking formatting consistency against the lab manual, and drafting initial sample dataset field ideas.
- **Prompts & Areas Reviewed:** Asked how Feature-Driven Development (FDD) maps to a 4-role student lab workflow across Experiments 2–10 and how to structure synthetic donor/request CSV schemas without personal data.
- **What Was Accepted:** Adopted the 5-step FDD cycle mapping (*Develop an Overall Model* through *Build by Feature*) and the synthetic CSV column structure for `blood_bank_directory_sample.csv`, `sample_donors.csv`, and `sample_blood_requests.csv`.
- **What Was Corrected and Why:** Adjusted the decision-matrix weights (`Early working release = 25`, `Risk control = 25`) and ratings personally to reflect emergency blood-matching priorities; verified every `SUMPRODUCT` and `RANK` formula in `exp1-decision-matrix.xlsx`; tailored all scope rules (90-day donation interval, ABO/Rh compatibility, masked phone numbers) to Blood Donor Network; and wrote the viva answers and final justification in our own words.

---

## Repository Link and Experiment Tag
- **GitHub Repository:** https://github.com/sandeepreddy95133/Sandeep.R-SoftwareEngineering24BCE0885
- **Report File:** `docs/exp01-process-model/exp1-process-model.md`
- **Decision Matrix:** `docs/exp01-process-model/exp1-decision-matrix.xlsx`
- **Product Backlog:** `docs/exp01-process-model/product-backlog.md`
- **Sample Datasets:** `docs/exp01-process-model/datasets/`
- **Release Tag:** `exp1-final`
