# Work Breakdown Structure (Four Views) & WBS Dictionary — Blood Donor Network

**Prepared by:** Sandeep.R (24BCE0885)  
**Course:** BCSE301P Software Engineering Lab  
**Process Model:** Feature-Driven Development (FDD)  
**Source Tree:** `blood-donor-wbs-product.drawio`

---

## 1. Product-Based WBS (Primary View — 100% Rule)
| Level 1 Deliverable | Work Package ID | Work Package Name | Linked Story / Scope |
| :--- | :---: | :--- | :--- |
| **1. Donor Management Module** | `1.1` | Donor registration & profile validation | `US-01` |
| | `1.2` | Availability toggle & 90-day eligibility tracker | `US-02` |
| | `1.3` | Preferred travel radius configuration | `US-03` |
| **2. Urgent Blood Request Module** | `2.1` | Urgent blood request submission & tracking | `US-04` |
| | `2.2` | Blood bank dashboard & priority filtering | `US-05` |
| **3. Matching & Eligibility Engine** | `3.1` | ABO/Rh compatibility & eligibility filter | `US-06` |
| | `3.2` | Dynamic search radius expansion engine | `US-07` |
| **4. SMS Alerts & Donation Workflow** | `4.1` | SMS gateway integration & one-tap response | `US-08` |
| | `4.2` | Donor acceptance & donation completion flow | `US-09` |
| **5. Administration, Privacy & Audit** | `5.1` | Hospital & blood bank verification | `US-10` |
| | `5.2` | Donor phone masking & role-based privacy | `US-11` |
| | `5.3` | Audit logs & CSV summary export | `US-12` |
| **6. Project Management, Modeling & QA** | `6.1` | FDD overall domain model, WBS & UML baseline | Exp 1–8 |
| | `6.2` | Unit, integration & Selenium UI test suite | Exp 9–10 |
| | `6.3` | FDD cycle reviews, risk checks & deployment | Release |

## 2. Process-Based WBS (FDD Lifecycle)
1. **Overall Domain Model & Planning:** `6.1`
2. **Requirements & Feature List:** `5.1`, `1.1`
3. **Design by Feature:** `1.2`, `2.1`, `3.1`, `5.2`
4. **Build by Feature:** `1.3`, `2.2`, `3.2`, `4.1`, `4.2`, `5.3`
5. **Testing & Privacy Verification:** `6.2`
6. **Cycle Reviews & Deployment:** `6.3`

## 3. Geographic-Based WBS (Two-Site + Cloud Split)
1. **Vellore Site (Backend APIs, Database & Core Matching):** `1.1`, `1.2`, `2.1`, `3.1`, `3.2`, `5.1`, `6.1`
2. **Chennai Site (Web/Mobile UI, Dashboard & QA):** `1.3`, `2.2`, `4.2`, `5.2`, `5.3`, `6.2`
3. **Cloud Infrastructure (SMS Gateway, CI/CD & Hosting):** `4.1`, `6.3`

## 4. Role-Based WBS
1. **Product Owner (Sandeep.R):** `5.1`, `6.3`
2. **Chief Architect (Sandeep.R):** `6.1`, `3.1`, `3.2`
3. **Feature Developers (Sandeep.R):** `1.1`, `1.2`, `1.3`, `2.1`, `4.1`, `4.2`
4. **Quality & Build Lead (Sandeep.R):** `2.2`, `5.2`, `5.3`, `6.2`

---

## 5. WBS Dictionary (8 Key Work Packages)
| WBS ID | Work Package | Description | Deliverable | Owner | Acceptance Criterion |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `1.1` | Donor registration & profile validation | Implement donor signup capturing blood group, age, weight, and pincode with input validation. | Donor registration API & UI form | Feature Developer (Sandeep.R) | Rejects age < 18, weight < 50 kg, or invalid blood group; persists valid donor record. |
| `1.2` | Availability toggle & 90-day eligibility tracker | Allow donors to mark availability and auto-compute 90-day cooldown from last donation date. | Eligibility rule service & profile toggle | Feature Developer (Sandeep.R) | Donors within 90 days of `last_donation_date` are flagged ineligible automatically. |
| `2.1` | Urgent blood request submission & tracking | Enable verified hospitals to submit urgent blood requests with units needed and urgency level. | Request creation API & status tracker | Feature Developer (Sandeep.R) | Generates unique `REQ-xxxx` ID, timestamp, and defaults status to `Open`. |
| `3.1` | ABO/Rh compatibility & eligibility filter | Match open requests with compatible, eligible, available donors within preferred radius. | Matching engine module & unit tests | Chief Architect (Sandeep.R) | Passes 100% ABO/Rh compatibility and 90-day filter checks on `sample_donors.csv`. |
| `3.2` | Dynamic search radius expansion engine | Expand search radius in steps (10 km -> 20 km -> 35 km) if fewer than 3 eligible donors match. | Radius-escalation scheduler logic | Chief Architect (Sandeep.R) | Automatically widens radius after 15 minutes with < 3 acceptances. |
| `4.1` | SMS gateway integration & one-tap response | Dispatch SMS alert with hospital name, blood group, and accept/decline response link. | SMS adapter + mock gateway logger | Feature Developer (Sandeep.R) | Logs delivery status, timestamp, and donor `Accepted` / `Declined` reply cleanly. |
| `5.2` | Donor phone masking & role-based privacy | Hide donor phone numbers from hospital staff until the donor explicitly accepts the request. | Privacy middleware & RBAC rules | Quality Lead (Sandeep.R) | Phone number remains masked in API responses and UI prior to acceptance. |
| `6.2` | Unit, integration & Selenium UI test suite | Build automated tests validating matching rules, privacy checks, and UI flows. | JUnit / Selenium test suite & report | Quality Lead (Sandeep.R) | All core test cases pass with zero critical privacy or matching defects. |
