# AI Text Utility Service — CI/CD & AI Coding Agent Workflow

A lightweight Python FastAPI service demonstrating an automated CI/CD pipeline and iterative feature development assisted by an AI Coding Agent, containerized for AWS cloud deployment.

## Architecture & Workflow
1. **AI Coding Agent (Loop Engineering):** Iterative development workflow (Plan → Generate Code → Run Automated Tests → Fix & Refactor) used to add the `/keywords` endpoint and maintain unit tests.
2. **Automated CI Pipeline (GitHub Actions):** Automatically triggers on every push/pull request to install dependencies and execute `pytest` unit tests.
3. **Cloud-Ready Containerization (AWS):** Packaged with Docker for deployment on AWS infrastructure (AWS EC2 / Amazon ECS).

## API Endpoints
- `GET /health` — Service health check
- `POST /analyze` — Returns word count, character count, and text preview
- `POST /keywords` — Extracts top frequent keywords from input text
