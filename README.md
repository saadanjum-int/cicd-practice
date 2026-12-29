# cicd-practice

A tiny todo app (FastAPI + React) for learning CI/CD.

## Run it

```sh
# terminal 1
cd backend
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/uvicorn main:app --reload

# terminal 2
cd frontend
npm install
npm run dev
```

Run the tests: `cd backend && .venv/bin/python -m pytest`

## The two pipelines

- **CI** (`.github/workflows/ci.yml`): pull request -> backend tests + frontend build
- **CD** (`.github/workflows/build.yaml`): push a tag -> work out the environment -> build image -> security scan -> push image -> notify deploy tool (pretend)

Release: `git tag stage-0.2.0 && git push origin stage-0.2.0`

## Exercises

1. On a new branch, break `add_todo` in `backend/main.py`, open a pull request and watch CI go red. Then fix it.
2. Write the missing test in `backend/test_main.py`.
3. In the repo settings, stop pull requests from merging while CI is red.
4. Make `build.yaml` run the tests before it builds the image.
5. Add a smoke test at the end of `build.yaml`.
