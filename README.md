# Selenium Test Automation Project

A structured **Selenium + Pytest** automation project designed for learning UI test automation step-by-step and building a resume-ready QA / DevOps portfolio.

## Project Structure
```text
.
├── pages/
│   └── base_page.py       # Base Page Object with explicit waits
├── tests/
│   ├── conftest.py        # Pytest WebDriver fixture (--headless support)
│   └── test_smoke.py      # Sample smoke & login tests
├── requirements.txt
└── README.md
```

## Setup & Run Tests
```bash
# 1. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run tests (with visible browser)
pytest -v

# 4. Run tests in headless mode + generate HTML report
pytest -v --headless --html=reports/report.html --self-contained-html
```

---

## Learning & Resume Roadmap

### Phase 1: Foundations (Locators & Basic Actions)
- [x] Project setup with `selenium` + `pytest`
- [ ] Practice finding elements using `ID`, `CSS_SELECTOR`, and `XPATH`
- [ ] Practice clicking, typing, clearing inputs, and reading text/attributes
- [ ] Test against practice sites (e.g., `the-internet.herokuapp.com`, `saucedemo.com`)

### Phase 2: Stability (Waits & Assertions)
- [x] Use `WebDriverWait` + `expected_conditions` instead of `time.sleep()`
- [ ] Handle dynamic elements, alerts, dropdowns (`Select`), and iframes
- [ ] Write clear `assert` statements for URLs, titles, and element states

### Phase 3: Clean Architecture (Page Object Model)
- [x] Create `BasePage` for shared actions
- [ ] Build dedicated page classes (e.g., `LoginPage`, `InventoryPage`)
- [ ] Keep test files focused on test logic, not raw selectors

### Phase 4: Pytest Power Features
- [x] Use `conftest.py` fixtures and CLI options (`--headless`)
- [ ] Add `@pytest.mark.parametrize` for data-driven login/form tests
- [ ] Capture screenshots automatically on test failure

### Phase 5: CI/CD & Reporting (Resume-Ready)
- [ ] Add `pytest-html` or Allure reporting
- [ ] Create a GitHub Actions workflow (`.github/workflows/tests.yml`) to run `--headless` tests on every push
- [ ] Document test coverage and add a status badge to this `README.md`
