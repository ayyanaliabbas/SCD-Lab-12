# CI Calculator – Lab Task 12

A simple Python calculator with automated unit testing using `unittest` and GitHub Actions.

## Files
- `calculator.py`: addition, subtraction, and multiplication functions.
- `test_calculator.py`: unit tests for all three functions.
- `.github/workflows/python-tests.yml`: runs tests automatically on every push.
- `requirements.txt`: no third-party dependencies are required.

## Run locally
```bash
python -m unittest discover -v
```

## GitHub setup
1. Create a new GitHub repository.
2. Upload/push all project files, including the `.github/workflows/` directory.
3. Open the repository's **Actions** tab.
4. Select **Python Unit Tests** and confirm that the workflow completes successfully.
5. Modify a calculator function or add a test, commit the change, and push it.
6. Open **Actions** again to verify that a new workflow run starts automatically.

## Screenshot deliverable
After the workflow succeeds on your own GitHub repository, take a screenshot of the
workflow run showing a green check mark and successful test step. A real GitHub
screenshot must be captured from your repository; it cannot be pre-created here.
