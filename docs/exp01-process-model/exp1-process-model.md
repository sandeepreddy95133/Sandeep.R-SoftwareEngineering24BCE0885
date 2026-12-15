# Experiment 1: Analysis and Identification of Suitable Process Models

| Item | Details |
| :--- | :--- |
| **Course** | BCSE301P Software Engineering Lab |
| **Faculty** | Prof Anil Kumar K, SCOPE, VIT Vellore |
| **Experiment** | 1 of 10 |
| **Date** | 14 December 2026 |
| **Project** | Blood Donor Network |
| **Name** | Sandeep.R |
| **Reg no** | 24BCE0885 |

## Aim
To understand the main features and requirements of our Blood Donor Network project. We will study how the system works and identify the challenges that may arise during development. We will compare six different software process models based on flexibility, risk, user feedback and project requirements. Each model will be evaluated using a weighted decision matrix. Based on the final scores, we will select the most suitable process model. Finally, we will explain the reasons for choosing that model for our project.

## Tools Used
1. Microsoft Word – Microsoft 365 (for report preparation).
2. Microsoft Excel – Microsoft 365 (for weighted decision matrix and score calculation).
3. Git – Version 2.x (for version control).
4. GitHub – Web-based platform (for repository management and submission).

## Brief Theory
A software process model is the plan a team follows to build software. It tells us in what order the work is done, such as requirements, design, coding and testing, and how changes are handled. Waterfall and the V-Model are classical models, where each phase is finished before the next one starts. Incremental, Prototyping and Spiral are evolutionary models, where the software is built and improved in several rounds. Scrum is an agile model, where the team works in short sprints and delivers a working part of the software at the end of each one.

No model is best for every project. The right choice depends on how clear the requirements are, how often they may change, how risky the project is, how early users want something working, and how much documentation is needed. To make the choice less of a guess, we use a weighted decision matrix. We give each criterion a weight out of 100, rate every model from 1 to 5 on each criterion, multiply rating by weight, and add them up. The model with the highest weighted score is the most suitable for that project.

## 1. Project and Team
| Role | Name (Reg. No.) | What they do |
| :--- | :--- | :--- |
| Product owner | Sandeep.R (24BCE0885) | Keeps the requirements and scope same across all experiments |
| Architect | Sandeep.R (24BCE0885) | Leads the modelling work in Modelio and draw.io |
| Quality lead | Sandeep.R (24BCE0885) | Checks each diagram against the earlier one and leads testing in Exp 9 |
| Scrum master / repo owner | Sandeep.R (24BCE0885) | Runs the team board, manages the Git repository and submits the work |

## 2. About the Project
Blood Donor Network is a web and mobile application that helps hospitals find blood donors quickly. A donor registers with his or her blood group and area. When a hospital or a blood bank needs blood urgently, it posts a request. The system then looks for nearby donors with the same blood group who are eligible to donate, and sends them an SMS. The donor accepts, and after the donation the hospital marks it as completed. The administrator looks after the hospitals, blood banks and user accounts.

At present people mostly look for blood through phone calls and messages, which wastes time in an emergency. Our system tries to reduce that time by matching requests with donors automatically.

- **Users:** donor, hospital, blood bank staff, administrator. The SMS service is an external system.
- **Included:** donor registration and eligibility check, posting requests, matching, SMS alerts, donation records.
- **Not included:** blood stock accounting, payments and any medical diagnosis.

### Main Actors and Their Responsibilities
| No. | Actor | What they do in the Blood Donor Network |
| :--- | :--- | :--- |
| 1 | Donor | Registers, maintains blood group and contact details, updates availability and responds to requests. |
| 2 | Hospital | Creates urgent blood requests, provides required blood group and location, and tracks responses. |
| 3 | Blood bank | Manages blood requests and coordinates with hospitals and potential donors. |
| 4 | SMS service (external system) | Sends request alerts and status notifications to donors. |
| 5 | Administrator | Manages hospitals, blood banks and user accounts. |

## 3. Key Factors of the Project
We looked at six factors that decide which process model fits our project.

| No. | Factor | Level | Reason |
| :--- | :--- | :--- | :--- |
| 1 | Stability of requirements | Medium | The main flow (request, match, notify) is clear, but rules like eligibility and search distance will probably change after feedback |
| 2 | Need for early delivery | Very high | Even a basic matching feature is useful in an emergency, and we also have a semester deadline |
| 3 | User feedback | High | Donors, hospitals and blood banks can be asked for their opinion |
| 4 | Risk | High | A wrong match, a missed alert or a leak of donor details can cause real harm |
| 5 | Team size and experience | Small, mixed | Only four students with different skill levels, so the process should not be heavy |
| 6 | Documentation needed | Medium | Needed for the lab record and viva, but no outside authority asks for detailed traceability |

## 4. Process Models Considered
| Model | Main idea | Suits when | Not good when |
| :--- | :--- | :--- | :--- |
| Waterfall | Each phase is done once, in order: requirements, design, coding, testing, deployment | Requirements are fixed and clear | Requirements change, and the user sees nothing until the end |
| V-Model | Waterfall where every design phase has a matching test phase | Safety-critical work that needs traceability | Changes are costly |
| Incremental | The system is built and delivered in parts, each part adding more features | Core requirements are known and early delivery helps | The overall architecture is not planned in advance |
| Prototyping | A quick sample is built to understand unclear requirements | Users are not sure what they want, especially the screens | People start treating the prototype as the final product |
| Spiral | Repeated cycles of planning, risk analysis, building and evaluation | Large projects with high risk | Too heavy for small teams and needs risk-analysis skill |
| Scrum | Short fixed sprints, each giving working software, with a backlog, stand-ups, review and retrospective | Requirements change and users are available for feedback | Fixed-price contracts with fixed scope |

## 5. Weighted Decision Matrix
### 5.1 Weights
We gave a weight to each criterion out of 100, based on what matters most for our project.

| Criterion | Weight | Reason |
| :--- | :---: | :--- |
| Handles changing requirements | 15 | Eligibility rules and hospital workflows are likely to change |
| Early working release | 25 | A working emergency-matching feature early gives the most value |
| Frequent user feedback | 10 | Helpful, but we can reach only a few real users during the semester |
| Risk control | 25 | Health data and wrong matches are the biggest worry |
| Fits a 4-member student team | 15 | The process should not need much extra management |
| Documentation and traceability | 10 | Required for the record, but not strictly regulated |
| **Total** | **100** | |

### 5.2 Ratings and Scores
Each model is rated from 1 (poor) to 5 (excellent) for every criterion. Weighted score = sum of (weight × rating) ÷ 100, so the maximum possible is 5.

| Criterion | Weight | Waterfall | V-Model | Incremental | Prototyping | Spiral | Scrum |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Handles changing requirements | 15 | 1 | 1 | 3 | 4 | 4 | 5 |
| Early working release | 25 | 1 | 1 | 4 | 3 | 3 | 5 |
| Frequent user feedback | 10 | 1 | 2 | 3 | 5 | 4 | 5 |
| Risk control | 25 | 2 | 4 | 3 | 2 | 5 | 3 |
| Fits a 4-member team | 15 | 4 | 3 | 4 | 4 | 2 | 4 |
| Documentation | 10 | 5 | 5 | 3 | 2 | 4 | 3 |
| **Weighted score (out of 5)** | **100** | **2.10** | **2.55** | **3.40** | **3.15** | **3.70** | **4.15** |

### 5.3 Sample Calculation (Scrum)
(15×5 + 25×5 + 10×5 + 25×3 + 15×4 + 10×3) ÷ 100 = (75 + 125 + 50 + 75 + 60 + 30) ÷ 100 = 415 ÷ 100 = 4.15

### 5.4 Ranking
1. Scrum: 4.15
2. Spiral: 3.70
3. Incremental: 3.40
4. Prototyping: 3.15
5. V-Model: 2.55
6. Waterfall: 2.10

## 6. Selected Model and Justification
We selected Scrum with two-week sprints, which has the highest weighted score of 4.15 out of 5. Our reasons are:
1. The main value of our project is the emergency matching feature, so we want a working version early. Scrum can give us this by the end of the first or second sprint.
2. Details such as donor eligibility, search distance and the hospital's approval steps will change once real users see the system. Sprint reviews let us handle such changes easily.
3. The team has only four students and the roles are already fixed, so Scrum is light enough for us to follow without much extra paperwork.
4. Donors, hospitals and blood banks can give feedback, and Scrum makes use of it at the end of every sprint.

Scrum scored only 3 for risk control and 3 for documentation. Spiral is best for risk (5), but it is too heavy for four students, so we will stay with Scrum and add a short risk review in every sprint, taken from the Spiral idea.

## 7. How We Will Tailor Scrum
| Aspect | What we will do |
| :--- | :--- |
| Sprint length | 2 weeks. Sprint 0 will be one week for setup, backlog and risk review |
| Sprint plan | Sprint 0: backlog, risks, repository. Sprint 1: donor registration and blood group profile. Sprint 2: posting requests and matching. Sprint 3: SMS alerts and donation confirmation. Sprint 4: admin part, testing, privacy checks and final demo |
| Meetings | Sprint planning (30 min), short stand-up of 10 min three times a week, sprint review with a donor or hospital contact, and a retrospective |
| Artefacts | Product backlog, sprint backlog, burndown chart, working increment, Definition of Done |
| Risk review | 30 minutes in every sprint planning, with a risk register updated each sprint |
| Documentation | UML diagrams from Experiments 3 to 8 are updated at the end of each sprint and kept in the docs folder |
| Definition of Done | Code reviewed, unit tests passed, acceptance criteria met, merged to main, and the related diagram updated |
| Tools | GitHub Projects (or Taiga) board, Git with feature branches, JUnit and Selenium for testing, CI pipeline |

## 8. Risks and How We Will Reduce Them
| Risk | How we will reduce it |
| :--- | :--- |
| Leak of donors' phone numbers and health details | Check privacy risks in Sprint 0, store only the data we need, give access by role, and include security checks in the Definition of Done |
| Wrong or missed matches in an emergency | Write acceptance tests for the matching rules before coding, and test with sample data every sprint |
| Scope creep (stock management, payments) | Keep a not-included list in the backlog; the product owner approves every new story |
| Documentation falls behind | Diagram update is part of the Definition of Done; the quality lead checks it at the end of each sprint |
| Dependence on the SMS service | Use a mock SMS service for testing and keep in-app notification as a backup |
| Unequal work in a small team | Roles rotate and the board shows who owns which task |

## 9. Result
We analysed the Blood Donor Network project on six factors and compared six process models (Waterfall, V-Model, Incremental, Prototyping, Spiral and Scrum) using a weighted decision matrix. Scrum scored highest with 4.15 out of 5, ahead of Spiral with 3.70, so we selected Scrum with two-week sprints, a risk review in every sprint planning, and diagrams updated after each sprint.

## 10. Conclusion
Through this experiment, we studied the core requirements and real-world constraints of our Blood Donor Network project to pick the right software development model. After comparing six models—Waterfall, V-Model, Incremental, Prototyping, Spiral, and Scrum—against key factors like early delivery, risk handling, flexibility, and team fit, Scrum came out on top with a weighted score of 4.15 out of 5, beating the Spiral model at 3.70. Working in short two-week sprints fits our project well because it lets us build a working emergency matching feature quickly, while still allowing us to adjust donor eligibility rules and search distances based on real user feedback. Since it is lightweight, it also works nicely for our small team without adding unnecessary management work. To make up for Scrum's weaker areas in risk control and documentation, we adapted it by adding a quick 30-minute risk check during each sprint planning session to protect donor data, and made updating our UML diagrams a strict part of our Definition of Done. Overall, this tailored Scrum setup gives us a practical way to deliver a reliable emergency blood-matching app on time while keeping our project records organized.
