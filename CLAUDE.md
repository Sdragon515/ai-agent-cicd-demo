# Project Rules & Guardrails

## Scope & Architecture
- Keep the service focused on FastAPI text endpoints (`/health`, `/analyze`, `/keywords`).
- Do not modify `Dockerfile` or `.github/workflows/` unless explicitly asked.
- Validate request/response payloads with explicit Pydantic schemas.

## Quality Gates Before Done
- Every new endpoint or behavior change must include unit tests in `test_app.py`.
- Run static checks (`ruff check .`) and unit tests (`pytest`) before considering a task complete.
- If a check fails, inspect the error output, fix the root cause in code/tests, and re-run checks (max 3 retry loops).
