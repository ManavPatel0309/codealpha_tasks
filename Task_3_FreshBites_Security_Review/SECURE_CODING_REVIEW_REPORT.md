# CodeAlpha Cyber Security Internship — Task 3
# Secure Coding Review Report

## 1. Project and Audit Scope

- **Application:** FreshBites — full-stack food ordering application
- **Primary language reviewed:** JavaScript (Node.js / Express backend)
- **Database:** MySQL
- **Payment integration:** Razorpay
- **Review approach:** Manual source-code inspection of the backend authentication, admin authorization, order-pricing, payment, webhook, routing, and server configuration code.
- **Evidence location:** [FreshBites_Project / Task3_Evidence](https://github.com/ManavPatel0309/FreshBites_Project/tree/main/Task3_Evidence)

This report records the security controls implemented for the identified findings and additional hardening recommendations observed during the source review. Runtime results are stated only where a corresponding test report exists.

## 2. Review Method

The review used manual inspection of the JavaScript source files in the FreshBites repository. The inspected areas included:

- Admin login and protected admin routes
- JWT authentication middleware
- Password verification and login rate limiting
- Order creation and server-side price calculation
- Razorpay payment verification and webhook processing
- Express middleware and Socket.IO event handling

The evidence folder contains the recorded runtime test notes and screenshots. This report does not claim that a dedicated static-analysis scanner was run.

## 3. Findings and Remediation

### F-01 — Missing or insufficient admin authorization

**Risk:** If admin endpoints are accessible without role-based authorization, an unauthenticated user or ordinary customer could access privileged data or operations.

**Remediation recorded:**
- Added JWT verification to the admin middleware.
- Required the decoded token role to be `admin`.
- Applied the middleware to protected admin routes while leaving the admin login route public.

**Current code review:** `server/middleware/adminMiddleware.js` verifies the JWT and checks the admin role. `server/routes/adminRoutes.js` applies the middleware to protected routes.

**Recorded tests:** Requests without a token and with an invalid token returned HTTP 401; a customer token returned HTTP 403; the valid admin-token dashboard test returned HTTP 200.

**Status:** Remediated in the reviewed code; recorded authorization tests passed.

### F-03 — Insecure admin password handling

**Risk:** Plaintext password fallback or weak password verification can expose administrator accounts to account compromise.

**Remediation recorded:**
- Rejects admin password records that do not appear to contain a bcrypt hash.
- Uses `bcrypt.compare()` to verify submitted passwords.
- Adds a login rate limiter configured for five attempts per 15-minute window.

**Current code review:** `server/controllers/adminController.js` checks the stored hash format and uses bcrypt comparison. `server/routes/adminRoutes.js` applies the rate limiter to the public admin login route.

**Recorded tests:** Valid login succeeded; incorrect and unknown admin credentials returned HTTP 401. The isolated rate-limit test returned HTTP 429 on attempt six. The evidence notes clarify that this rate-limit test used an isolated Express test server, not a deliberate flood against the production admin endpoint.

**Status:** Remediated in the reviewed code; recorded login and isolated rate-limit tests passed.

### F-04 — Client-controlled order pricing

**Risk:** A client can modify browser requests. Trusting a submitted item price or total could allow an order to be placed for less than the database price.

**Remediation recorded:**
- Retrieves item prices from the MySQL database on the server.
- Validates food IDs and quantities.
- Rejects duplicate or unavailable food items.
- Calculates subtotal, GST, delivery fee, discount, and final total on the backend.

**Current code review:** `server/services/orderPricing.js` obtains product prices from the `foods` table and computes totals server-side.

**Recorded tests:** The manipulated client-price test was recorded as passing. Test order #14 was created during that test and subsequently cancelled.

**Status:** Remediated in the reviewed code; manipulated-price test recorded as passed.

### F-05 — Payment verification and webhook replay protection

**Risk:** Accepting unverified payment callbacks or processing the same payment event repeatedly could result in forged payment status or duplicate order/credit processing.

**Remediation recorded:**
- Verifies Razorpay signatures using HMAC-SHA256.
- Uses the raw webhook request body.
- Compares signatures using a constant-time comparison helper.
- Checks payment/order association.
- Uses database transactions and duplicate-processing checks.

**Current code review:** The webhook route is registered with `express.raw({ type: "application/json" })` before the general JSON parser. The payment controller contains signature-verification and duplicate-processing logic.

**Recorded tests:** Valid local signature returned HTTP 200; invalid signature returned HTTP 400; duplicate webhook replay did not create another order; Razorpay Test Mode delivery and checkout were recorded as successful.

**Status:** Remediated in the reviewed code; recorded webhook and payment tests passed.

## 4. Additional Hardening Recommendations

The following are observations from the current source review. They are recommendations for further improvement and are **not represented as fixes already completed**.

### R-01 — Restrict Express CORS origins

**Observation:** The Express CORS middleware currently uses `origin: true`, which reflects the requesting origin rather than enforcing the explicit allowlist used elsewhere in the server configuration.

**Recommendation:** Use a strict production allowlist of trusted frontend origins. Keep local development origins in development-only configuration and review credentialed cross-origin access carefully.

**Status:** Recommendation — not recorded as remediated.

### R-02 — Authenticate and authorize Socket.IO location updates

**Observation:** The Socket.IO connection handler accepts a `rider-location` event and broadcasts the supplied coordinates. The inspected handler does not show socket authentication or a check that the sender is an authorized rider.

**Risk:** An arbitrary connected client may be able to submit misleading location updates.

**Recommendation:** Authenticate Socket.IO connections using a verified token, authorize rider identity for location updates, validate latitude and longitude ranges and numeric types, and broadcast only accepted updates.

**Status:** Recommendation — not recorded as remediated.

### R-03 — Reduce request body size limits

**Observation:** General JSON and URL-encoded parsers are configured with a 50 MB limit.

**Risk:** Large request bodies can increase memory and resource consumption.

**Recommendation:** Use smaller route-appropriate limits, and handle file uploads through a dedicated upload middleware with file-size and content-type validation.

**Status:** Recommendation — not recorded as remediated.

### R-04 — Avoid returning internal exception details

**Observation:** The admin login error handler returns `error.message` in its JSON response.

**Risk:** Internal exception details can disclose implementation or infrastructure information.

**Recommendation:** Return a generic client-facing error and retain detailed diagnostics only in access-controlled server logs. Apply the same review to other API error handlers.

**Status:** Recommendation — not recorded as remediated.

## 5. Secure Coding Recommendations

1. Enforce authentication and role-based authorization on every privileged route.
2. Store passwords using a modern password-hashing function such as bcrypt or Argon2; never store plaintext passwords.
3. Apply login throttling and monitor repeated authentication failures.
4. Recalculate all security-sensitive prices and totals on the server using trusted database records.
5. Verify payment signatures and payment state on the server; make payment processing idempotent.
6. Use parameterized SQL queries and validate all user-controlled input.
7. Restrict CORS to trusted origins and authenticate real-time socket connections.
8. Keep secrets in environment configuration and never commit secret files to source control.
9. Return generic errors to clients while recording useful, protected server-side diagnostics.
10. Re-run security tests after changes and retain reproducible evidence.

## 6. Evidence Index

The following evidence files are maintained in the FreshBites repository:

- [F-01 Admin Authorization Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F01_Admin_Authorization_Testing.md)
- [F-01 Authorization Screenshot](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F01_Admin_Authorization.png)
- [F-03 Admin Password Security Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F03_Admin_Password_Security_Testing.md)
- [F-03 Password Security Screenshot](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F03_Admin_Password_Security.png)
- [F-04 Server-Side Price Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F04_Server_Side_Price_Testing.md)
- [F-04 Price Validation Screenshot](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F04_Server_Side_Price_Validation.png)
- [F-05 Payment Webhook Security](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F05_Payment_Webhook_Security.md)
- [F-05 Payment Webhook Testing](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F05_Payment_Webhook_Testing.md)
- [F-05 Webhook Raw Body Configuration Screenshot](https://github.com/ManavPatel0309/FreshBites_Project/blob/main/Task3_Evidence/F05_Webhook_Raw_Body_Configuration.png)

## 7. Conclusion

The manual review identified and documented security concerns relating to admin authorization, admin password handling, client-controlled pricing, and payment webhook verification. Remediation for these four areas is present in the reviewed source code, and the linked evidence records the tests performed.

The review also identified further hardening opportunities involving permissive CORS configuration, unauthenticated Socket.IO location updates, large request-body limits, and exposure of internal error messages. These remain recommendations and should be addressed and retested before describing them as fixed.

**Project source:** [FreshBites_Project](https://github.com/ManavPatel0309/FreshBites_Project)  
**Task evidence:** [Task3_Evidence](https://github.com/ManavPatel0309/FreshBites_Project/tree/main/Task3_Evidence)
