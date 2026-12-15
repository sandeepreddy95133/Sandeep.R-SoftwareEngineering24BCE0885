# Product Backlog — Blood Donor Network

**Prepared by:** Sandeep.R (24BCE0885)  
**Course:** BCSE301P Software Engineering Lab  
**Process Model:** Feature-Driven Development (FDD)  
**Repository:** https://github.com/sandeepreddy95133/Sandeep.R-SoftwareEngineering24BCE0885

This backlog captures the initial set of 12 user stories organized by FDD feature areas for the Blood Donor Network project.

| ID | FDD Feature Area | User Story | Acceptance Criteria | Priority | Planned Cycle |
| :--- | :--- | :--- | :--- | :---: | :--- |
| US-01 | Donor Management | As a donor, I want to register with my blood group, age, weight, and area pincode so that hospitals can find me during emergencies. | Form validates required fields, valid blood group (A/B/AB/O +/-), age >= 18, weight >= 50 kg. | High | Feature Cycle 1 |
| US-02 | Donor Management | As a donor, I want to toggle my availability status and update my last donation date so that I am not alerted when unavailable. | Donor status saves immediately; donors within 90 days of last donation are marked ineligible automatically. | High | Feature Cycle 1 |
| US-03 | Donor Management | As a donor, I want to set my preferred travel radius in kilometers so that I only receive nearby requests. | Radius accepts values from 5 km to 50 km and filters matching queries. | Medium | Feature Cycle 1 |
| US-04 | Urgent Blood Requests | As a hospital staff member, I want to post an urgent blood request with blood group, units needed, and urgency level so that matching begins immediately. | Request receives a unique ID, timestamp, and defaults to `Open` status. | High | Feature Cycle 2 |
| US-05 | Urgent Blood Requests | As a blood bank coordinator, I want to view and filter active blood requests by blood group and urgency so that I can prioritize critical cases. | Dashboard sorts `Critical` requests first and updates counts in real time. | High | Feature Cycle 2 |
| US-06 | Matching & Eligibility Engine | As a hospital staff member, I want the system to automatically match compatible, eligible donors within the target radius so that I do not have to call people manually. | Matching checks blood group compatibility, 90-day gap since last donation, availability flag, and distance. | Critical | Feature Cycle 2 |
| US-07 | Matching & Eligibility Engine | As a blood bank coordinator, I want the search radius to expand in steps when fewer than three eligible donors match nearby so that critical requests still find donors. | Search expands from 10 km to 20 km to 35 km when no donor accepts within 15 minutes. | Medium | Feature Cycle 2 |
| US-08 | SMS Alerts & Notifications | As an eligible donor, I want to receive an SMS alert with hospital name, blood group, and a one-tap response link so that I can accept or decline quickly. | Mock/gateway SMS logs delivery status, timestamp, and donor response (`Accepted` / `Declined`). | Critical | Feature Cycle 3 |
| US-09 | SMS Alerts & Notifications | As a hospital staff member, I want to see which donors accepted a request and mark the donation as completed once finished so that duplicate alerts stop. | Accepting updates request to `Matched`; marking completed updates donor's last donation date. | High | Feature Cycle 3 |
| US-10 | Administration & Audit | As an administrator, I want to verify and approve new hospital and blood bank accounts before they post requests so that fake alerts are prevented. | Unverified accounts cannot submit urgent requests; approval action is logged. | High | Feature Cycle 4 |
| US-11 | Administration & Audit | As an administrator, I want to mask donor phone numbers until a donor accepts a request so that donor health and contact data stay private. | Donor contact numbers remain hidden in hospital views prior to acceptance. | Critical | Feature Cycle 4 |
| US-12 | Administration & Audit | As a quality lead, I want to view a donation history and alert log summary so that response times and failed alerts can be audited. | Report exports CSV summary of requests, match counts, and completion status. | Low | Feature Cycle 4 |
