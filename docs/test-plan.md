# Test Plan — QA Automation Portfolio

## 1. Scope

This portfolio demonstrates API and UI test automation in Python.
It covers one realistic e-commerce flow (login, browse, sort, cart,
checkout) and one REST API resource set (posts and users). It does not
cover performance, security, accessibility, mobile, or production data.

## 2. Systems under test (demo sites only)

| Site | URL | Purpose | Credentials / data |
| --- | --- | --- | --- |
| SauceDemo | https://www.saucedemo.com | UI: login, inventory, cart, checkout | Demo users from the site itself, e.g. `standard_user` / `secret_sauce` and `locked_out_user` |
| JSONPlaceholder | https://jsonplaceholder.typicode.com | API: `/posts`, `/users` | Public fake API; no auth; writes are echoed, not persisted |

Both sites are public demo/fake services. No real production site is
tested, no real user data is used, and no employment or affiliation
with either site is claimed.

## 3. Test types

- **API tests** (`tests/api/`, marker `api`): status codes, response
  fields and types, create/update/delete, and negative cases, using
  `requests` through a shared session fixture.
- **UI tests** (`tests/ui/`, marker `ui`): browser flows with
  Playwright (sync API, headless Chromium) and the Page Object Model.
  Page Objects hold locators and actions only; assertions live in tests.
- **Smoke tests** (marker `smoke`): valid login, add to cart, and the
  end-to-end checkout — the smallest set that proves the main flow works.

## 4. Coverage

### API — positive

| Area | Covered |
| --- | --- |
| List posts | 200, 100 items, required fields and types on every item |
| Get one post | ids 1, 2 and 50, expected id and fields |
| Create post | 201, payload echoed, new id present |
| Update post | 200, updated title returned |
| Delete post | 200 |
| List users | 200, 10 users, required fields, email format, nested address/company |
| Get one user | ids 1 and 2, expected names |

### API — negative

| Case | Expected |
| --- | --- |
| Non-existent post (`/posts/999999`) | 404 |
| Non-numeric post id (`/posts/not-a-number`) | 404 |
| Non-existent user (`/users/999999`) | 404 |

### UI — positive

| Flow | Covered |
| --- | --- |
| Valid login | Inventory page loads, product names visible |
| Add to cart | Cart badge count and cart contents |
| Sort by price | Low-to-high and high-to-low ordering verified |
| Sort by name | Z-to-A ordering verified |
| Complete checkout | End-to-end order, "Thank you for your order" header |

### UI — negative

| Case | Expected |
| --- | --- |
| Locked-out user | Error mentions "locked out" |
| Wrong password | Error mentions credentials do not match |
| Empty username and/or password | Required-field error for the missing field |
| Checkout with missing first name | "First Name is required" error |

## 5. Test data and determinism

- API data comes from the live fake API, so counts (100 posts, 10 users)
  and names (for example "Leanne Graham") are asserted as documented
  behaviour of that fake API. If the fake API changes, those tests should
  be updated, not weakened silently.
- UI data uses the demo accounts published by SauceDemo itself.
- UI tests use a fresh browser context per test, so cart and login state
  do not leak between tests.

## 6. Risks and limitations

- The suite depends on two external demo sites. If either site is down,
  slow, or changes its selectors/contract, tests will fail for reasons
  unrelated to the test code. Check the site first before changing an
  assertion.
- JSONPlaceholder does not persist writes, so create/update/delete
  tests verify the response, not a later read-back.
- The suite runs headless Chromium only. It has not been verified in
  other browsers, and it does not test visual layout.
- No degree, employment history, or test result is claimed beyond what
  is in the author's own CV and what a test run actually reports.

## 7. How to extend

- Add a Page Object per new page, keep assertions in tests, and reuse
  the existing `page` fixture.
- Add API tests per new endpoint, following the existing pattern:
  status code first, then fields, then one negative case.
- Add markers in `pytest.ini` before using a new marker in CI.
- Prefer `pytest.mark.parametrize` for data variations (users, ids,
  sort orders) instead of copying a test body.
