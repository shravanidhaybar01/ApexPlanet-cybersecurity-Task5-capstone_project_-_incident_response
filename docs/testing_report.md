
# PhishGuard - Testing Report

## 1. Objective

To evaluate the functionality and basic security controls of the PhishGuard application.

## 2. Testing Environment

- Operating System: Windows
- IDE: Visual Studio Code
- Backend: Python and Flask
- Database: SQLite
- Browser: Chrome

## 3. Functional Test Cases

| ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC01 | Application startup | Application starts | [Enter result] |
| TC02 | Admin login | Login works | [Enter result] |
| TC03 | Dashboard | Dashboard loads | [Enter result] |
| TC04 | Simulation creation | Simulation is created | [Enter result] |
| TC05 | Exercise page | Exercise loads | [Enter result] |
| TC06 | Click simulation | Event is recorded | [Enter result] |
| TC07 | Report submission | Report event is recorded | [Enter result] |
| TC08 | Awareness quiz | Quiz result is generated | [Enter result] |
| TC09 | Reports page | Records are displayed | [Enter result] |

## 4. Security Testing

### Authentication Testing
Verify that unauthorized users cannot access protected administrative pages.

### CSRF Testing
Verify that protected POST requests reject missing or invalid CSRF tokens.

### Rate Limiting Testing
Verify that excessive requests are limited according to the configured application policy.

### Input Validation
Test invalid and unexpected inputs in the application's forms.

### Session Testing
Verify logout behavior and protected page access.

## 5. Evidence

Attach screenshots of:

1. Application homepage or login.
2. Dashboard.
3. Simulation page.
4. Exercise page.
5. Recorded interaction.
6. Phishing report.
7. Quiz result.
8. Reports page.
9. Security testing output.

## 6. Conclusion

Testing is intended to verify the application's functionality and implemented security controls.

Final test results must be recorded after execution.
