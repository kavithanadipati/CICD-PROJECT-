# Flask CI/CD Project

A small Flask service with an end-to-end GitHub Actions CI/CD pipeline.

## Endpoints

- `GET /` — welcome message
- `GET /health` — container and deployment health check

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open http://localhost:5000 and http://localhost:5000/health.

## Run tests

```powershell
pytest -v
```

## Run with Docker

```powershell
docker compose up --build
```

The application is available at http://localhost:5000.

Stop the stack:

```powershell
docker compose down
```

## CI/CD pipeline

The GitHub Actions workflow at `.github/workflows/ci-cd.yml`:

1. Runs tests for pull requests and pushes.
2. Builds a Docker image after tests pass.
3. Publishes the image to GitHub Container Registry for pushes to `main` and version tags.
4. Starts the published image and performs a health-check smoke test.

### Publish setup

Push this repository to GitHub and ensure Actions has repository read and package write permissions under **Settings > Actions > General > Workflow permissions**.

- `main` pushes publish tags such as `main` and `sha-<commit>`.
- `v1.0.0` tags publish matching version tags.

Pull images with:

```powershell
docker pull ghcr.io/<owner>/<repository>:main
docker run --rm -p 5000:5000 ghcr.io/<owner>/<repository>:main
``