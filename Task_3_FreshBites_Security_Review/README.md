# CodeAlpha Task 3 – FreshBites Security Review

## Project
**FreshBites – Full-Stack Food Ordering Application**

This task documents a security review and remediation work performed on the FreshBites application. The application source code and supporting security evidence are maintained in the dedicated project repository.

## Consolidated Security Review Report
[Read the Secure Coding Review Report](./SECURE_CODING_REVIEW_REPORT.md)

## Project Repository
[FreshBites_Project – source code](https://github.com/ManavPatel0309/FreshBites_Project)

## Security Findings Addressed

| Finding | Area | Remediation summary |
|---|---|---|
| F-01 | Admin authorization | Protected admin routes with JWT verification and admin-role authorization |
| F-03 | Admin password security | Enforced bcrypt password-hash validation and comparison; added rate limiting to admin login |
| F-04 | Order price validation | Recalculated item prices and order totals on the server using database prices |
| F-05 | Payment webhook security | Added Razorpay webhook signature verification, raw-body validation, and duplicate-payment/order protection |

## Evidence and Test Reports

All screenshots and detailed Markdown test reports are available in the project's evidence folder:

[Open Task3_Evidence](https://github.com/ManavPatel0309/FreshBites_Project/tree/main/Task3_Evidence)

Direct reports:
- [F-01 Admin Authorization Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F01_Admin_Authorization_Testing.md)
- [F-03 Admin Password Security Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F03_Admin_Password_Security_Testing.md)
- [F-04 Server-Side Price Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F04_Server_Side_Price_Testing.md)
- [F-05 Payment Webhook Security](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F05_Payment_Webhook_Security.md)
- [F-05 Payment Webhook Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F05_Payment_Webhook_Testing.md)

## Important Notes
- The FreshBites source repository is the authoritative location for the application code and evidence files.
- Do not commit environment files, API keys, payment secrets, passwords, or dependency folders.
- Test results in the linked reports describe the recorded tests; review the reports and screenshots before final internship submission.

## Submission
This folder is the Task 3 entry point for the CodeAlpha internship task collection.
