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

## Your part: the tests

The app code is finished. Open `backend/test_main.py`, read the example, then write the tests listed under it.
