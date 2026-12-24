# Software_System_6th

A simple Body Mass Index (BMI) calculator in Python. Categories follow the WHO classification for adults.

## Usage

```bash
PYTHONPATH=src python -m bmi.calculator 70 1.75   # weight (kg) and height (m)
# BMI: 22.9 (Normal weight)
```

## Development

```bash
pip install pytest pytest-cov ruff==0.4.4 pdoc
pytest tests/ -v --cov=src
ruff check . && ruff format --check .
PYTHONPATH=src pdoc --output-directory docs bmi
```

## CI

| Workflow | File | Content |
|---|---|---|
| Run Tests | `.github/workflows/pytest.yml` | pytest with coverage (Python 3.8–3.11) |
| Linter check | `.github/workflows/linter.yml` | Ruff lint and format check |
| API documents | `.github/workflows/api-docs.yml` | Generate API docs from docstrings with pdoc (not covered in class) |

## Assignment: Mini Report-6 (Automating Testing Process)

### Task

Integrate **three CI builds** into a software system that you own. The system must not be one of the sample systems used in this class.

- At least **one** of the three CI builds must be one that was **not covered in this course**.
- CI builds covered in the course include: pytest (tests), linter (Ruff), coverage measurement, fuzzing (CIFuzz), and continuous delivery (deployment).
- Examples of CI builds not covered in the course:
  - E2E test
  - Performance test
  - Generate API documents
  - Update CHANGE_LOG
  - Release product / publish packages (e.g., rpm)
  - Notification to Slack / Teams
  - Build skipping for documentation-only commits

### Report Requirements

For **each** CI build, the report must include:

1. The name and purpose of the CI build
2. Configuration details
3. Screenshots or logs demonstrating successful integration
4. The benefits (e.g., detected issues) found by the CI

### Submission

- Submit via "Mini Report-6" of this class on Universal Passport.
- Attach the report as a **PDF** file.
- **Deadline: December 27, 2026, 23:59 (JST)**
