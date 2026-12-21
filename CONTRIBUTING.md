# Contributing to QueueWise

Thank you for contributing to QueueWise!

This document defines the development workflow and coding standards
for all project contributors.

## 1. Branch Strategy

We follow a feature-branch workflow.

- `main`: Stable and reviewed code.
- `develop`: Integration branch.
- `feature/*`: New features.
- `fix/*`: Bug fixes.
- `docs/*`: Documentation changes.

Do not directly push unfinished work to `main`.

## 2. Branch Naming

Use descriptive branch names.

Examples:

- `feature/user-authentication`
- `feature/queue-management`
- `feature/customer-dashboard`
- `fix/token-allocation`
- `docs/api-documentation`

## 3. Contribution Workflow

1. Pull the latest changes from `develop`.
2. Create a feature branch.
3. Implement the assigned task.
4. Run relevant tests.
5. Check code quality.
6. Commit changes with a meaningful message.
7. Push your feature branch.
8. Open a Pull Request targeting `develop`.
9. Request review from the other developer.
10. Merge after approval and successful checks.

## 4. Commit Convention

Use the following format:

`type: short description`

Examples:

- `feat: add user registration endpoint`
- `fix: prevent duplicate queue tokens`
- `docs: update architecture documentation`
- `test: add queue allocation tests`
- `refactor: simplify authentication service`

## 5. Backend Standards

- Follow PEP 8.
- Use meaningful names.
- Add type hints.
- Validate requests using Pydantic.
- Separate business logic from API routes.
- Write tests for important functionality.
- Never expose passwords or secrets.

## 6. Frontend Standards

- Use TypeScript.
- Build reusable React components.
- Separate API communication from UI components.
- Handle loading, error, and empty states.
- Keep components focused and maintainable.

## 7. Testing

Backend:
- Pytest
- HTTPX

Frontend:
- Vitest
- React Testing Library

End-to-end:
- Playwright

## 8. Pull Request Guidelines

Every Pull Request should include:

- A descriptive title.
- A summary of changes.
- Related task or issue, if applicable.
- Screenshots for UI changes.
- Test results.
- Configuration or migration notes, if applicable.

## 9. Security

- Never commit `.env` files.
- Never commit API keys or passwords.
- Validate and authorize protected operations.
- Report security issues privately.

## 10. Team Collaboration

Both developers should:

- Discuss major architectural changes.
- Keep assigned tasks updated.
- Review each other's code.
- Document important technical decisions.
- Avoid modifying another developer's active feature without discussion.

Thank you for helping build QueueWise!
