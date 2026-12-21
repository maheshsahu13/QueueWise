# QueueWise

**Smart Real-Time Queue Management System**

QueueWise is a full-stack queue management platform designed to replace
physical waiting lines with virtual tokens, real-time queue tracking,
and centralized queue administration.

## Project Objectives

- Allow customers to join queues remotely.
- Generate unique queue tokens.
- Track queue positions in real time.
- Estimate customer waiting times.
- Allow administrators to manage service counters.
- Maintain reliable queue ordering under concurrent requests.

## Core Features

### Customer
- Registration and login.
- Browse available services.
- Join a queue and receive a token.
- Track queue position and estimated waiting time.
- Cancel active tokens.
- View queue history.

### Administrator
- Manage services and counters.
- View active queues.
- Call the next customer.
- Skip or serve tokens.
- Pause and resume queues.
- View queue analytics.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, TypeScript, Vite |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| Validation | Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Cache | Redis |
| Real-time | WebSockets |
| Background Jobs | Celery |
| Authentication | JWT, Argon2 |
| Testing | Pytest, Vitest, Playwright |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |

## Architecture

QueueWise follows a modular monolithic architecture.

PostgreSQL is the primary source of truth. Redis supports caching,
event distribution, and background job coordination.

WebSockets provide real-time communication between the backend
and connected customers and administrators.

Critical queue operations are handled transactionally to maintain
consistency during concurrent requests.

## Repository Structure

- `frontend/` - React application.
- `backend/` - FastAPI application.
- `infrastructure/` - Docker and deployment scripts.
- `docs/` - Technical documentation.
- `.github/` - GitHub workflows.

## Development Status

**Currently under active development.**

## Getting Started

Development and installation instructions will be added as the
application components are implemented.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before contributing.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file.
