
# Portfolio Website - QA Test Report

## Project Information
- Project: QA & AI Engineering Portfolio
- Environment: GitHub Pages
- Browser: Google Chrome
- Execution Date: 23 December 2026

## Functional Testing

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Open homepage | Page loads | Loaded successfully | PASS |
| TC02 | About navigation | Correct section opens | Verified | PASS |
| TC03 | Experience navigation | Correct section opens | Verified | PASS |
| TC04 | Skills navigation | Correct section opens | Verified | PASS |
| TC05 | Projects navigation | Correct section opens | Verified | PASS |
| TC06 | Contact navigation | Correct section opens | Verified | PASS |
| TC07 | LinkedIn link | Correct profile opens | Accessible | PASS |
| TC08 | GitHub link | Correct profile opens | Accessible | PASS |
| TC09 | Resume link | PDF opens | Initially returned 404 | FAIL - FIXED |
| TC10 | Resume link retest | PDF opens correctly | Working after HTML correction | PASS |
| TC11 | Page refresh | Page loads correctly | Verified | PASS |

## Responsive Testing

| Test ID | Device | Actual Result | Status |
|---|---|---|---|
| RT01 | Desktop | Layout displays correctly | PASS |
| RT02 | Mobile | Layout displays correctly | PASS |

## Defect Report

### BUG-001: Resume link returns 404

**Severity:** Medium

**Description:** Clicking the resume link returned a 404 Not Found error.

**Root Cause:** Incorrect PDF filename reference in index.html.

**Resolution:** Updated the href attribute to match the actual uploaded PDF filename.

**Retest Result:** PASS

## Test Execution Summary

- Total test scenarios: 13
- Passed after retesting: 13
- Open defects: 0
- Fixed defects: 1

## Overall Result

Portfolio functional and responsive checks completed successfully.
