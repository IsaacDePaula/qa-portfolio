# QA Automation Portfolio

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-9.2.0-0A9EDC?logo=pytest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-1.65.3-2EAD33?logo=playwright&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Automated API and UI tests written in Python with **pytest**, **Playwright** and **requests**, using the Page Object Model. The suite targets two public demo sites only, so it can be run by anyone without credentials or access to a real product.

**Author:** Isaac Furtado de Paula
**LinkedIn:** https://www.linkedin.com/in/isaac-de-paula-4358ba388
**GitHub:** https://github.com/IsaacDePaula

> Note: SauceDemo and JSONPlaceholder are public demo / fake-API sites used here for portfolio purposes only. This project does not claim employment at, or affiliation with, either site, and it contains no real user data.

## What it tests

### API — JSONPlaceholder (`https://jsonplaceholder.typicode.com`)

- `GET /posts`: list returns 200 and 100 posts, every post has `userId`, `id`, `title` and `body`.
- `GET /posts/{id}`: single post returns the expected id and fields (parametrized).
- `POST /posts`: creating a post returns 201 and echoes the payload.
- `PUT /posts/1`: updating a post returns 200 with the updated title.
- `DELETE /posts/1`: deleting a post returns 200.
- Negative cases: non-existent post and non-numeric id return 404.
- `GET /users`: list returns 200 and 10 users with required fields, nested `address` and `company`.
- `GET /users/{id}`: single user returns the expected name (parametrized); non-existent user returns 404.

### UI — SauceDemo (`https://www.saucedemo.com`)

- Login: valid login (`standard_user` / `secret_sauce`), locked-out user, wrong password, and empty username/password cases.
- Inventory: add to cart, remove from cart, sort by price (low-to-high and high-to-low) and by name (Z to A).
- Checkout: complete end-to-end checkout, and checkout with a missing first name shows the required-field error.

## Test counts

- API tests: 15
- UI tests: 13
- **Total: 28 tests** (verified with `pytest --collect-only -q`; see the verification note in the test plan if a run in a different environment collects a different count because of a local change).

Markers: `api`, `ui`, `smoke`.

## Project structure

```text
.
├── conftest.py                 # API session and Playwright browser/page fixtures
├── pytest.ini                  # testpaths and markers
├── requirements.txt            # pinned dependencies
├── pages/                      # Page Objects (locators + actions, no assertions)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── api/
│   │   ├── test_posts_api.py
│   │   └── test_users_api.py
│   └── ui/
│       ├── test_login.py
│       └── test_checkout.py
├── docs/
│   └── test-plan.md
└── .github/workflows/ci.yml    # GitHub Actions CI
```

## How to run

Requires Python 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v
```

Run only one group:

```bash
python -m pytest tests/api -v
python -m pytest tests/ui -v
python -m pytest -m smoke -v
```

On Windows (PowerShell), replace `source .venv/bin/activate` with `.venv\Scripts\Activate.ps1`.

## Stack

- Python 3.12
- pytest 9.2.0
- Playwright 1.65.3 (Python, sync API, headless Chromium)
- requests 2.34.2

## CI

`.github/workflows/ci.yml` runs on push and pull request: Python 3.12, installs dependencies, installs Chromium, and runs `pytest -m "api or ui"`. No CI badge is claimed here because a badge is only accurate once the repository exists on GitHub and the workflow has run there.

## How to extend

See `docs/test-plan.md` for scope, coverage, limitations, and ideas: add a second UI user, API pagination/filter checks, or a new Page Object for a new flow, keeping assertions in tests and actions in Page Objects.

---

## PT-BR (resumo)

Portfólio de automação de testes em Python (pytest + Playwright + requests), com Page Objects, testes de API no JSONPlaceholder e testes de interface no SauceDemo, dois sites públicos de demonstração. Para rodar, crie um ambiente virtual, instale `requirements.txt`, instale o Chromium do Playwright e execute `pytest`. O passo a passo para publicar no GitHub está em `PUSH_TO_GITHUB.md`.
