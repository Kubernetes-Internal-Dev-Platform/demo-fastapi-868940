# demo-fastapi-868940

Created by the platform's end-to-end test

Owned by **golden-868940**. Start in `app/main.py`.

```sh
uv sync
uv run uvicorn app.main:app --port 8080 --reload
uv run pytest
```

Then check <http://localhost:8080/readyz> and <http://localhost:8080/metrics>.

## Releasing

Work on a branch and open a pull request. When it merges to `main`, the pipeline tests, scans, builds and signs an image. Settings for the development environment are in `deploy/dev.yaml`.

The platform created this repository from its `fastapi` template. Keep `.copier-answers.yml`: upgrades need it.
