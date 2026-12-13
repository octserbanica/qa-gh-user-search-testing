# GitHub User Search: Selenium UI + API Test Automation

[![QA Tests](https://github.com/octserbanica/qa-gh-user-search-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/octserbanica/qa-gh-user-search-testing/actions/workflows/ci.yml)

UI and API test automation for the [GitHub User Search](https://gh-users-search.netlify.app/) web app and the
GitHub REST API behind it, built with Python, Pytest, Selenium and requests.

## What it covers

**UI (Selenium, Page Object Model, explicit waits)**
- Searching a valid user shows the right profile
- Each search uses the app's GitHub API quota; an empty search does not
- Unknown user: the page stays usable for the next search
- Two real defects in the app, kept as `xfail` with the reason (see below)

**API (requests)**
- User lookup, response fields and types, case-insensitive usernames
- Repos endpoint page size, rate-limit headers
- 404 handling for unknown users and invalid username formats

## Defects found in the app

| Check | Expected | Actual |
|---|---|---|
| Search for a user that does not exist | An error message | No message; the previous profile stays on screen |
| User without a Twitter account | No handle shown | Shown as `@john doe` |

## Run it

```bash
pip install -r requirements.txt
pytest                 # all tests, HTML report in reports/report.html
pytest -m api          # API only
HEADED=1 pytest -m ui  # watch the browser (Windows: set HEADED=1)
```

Chrome must be installed; Selenium Manager downloads the matching driver automatically.
CI runs on every push and weekly, and uploads the HTML report as a build artifact.

## Structure

```
pages/        Page object for the search page
utils/        GitHub API client
tests/ui/     Selenium tests
tests/api/    API tests
.github/      CI pipeline
```
