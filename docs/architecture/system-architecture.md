# QueueWise - System Architecture

## 1. Overview

QueueWise is a smart, real-time queue management platform.

It uses a modular monolithic architecture. The application is divided into functional modules while sharing a common backend deployment.

The architecture prioritizes:
- Maintainability
- Reliability
- Data consistency
- Real-time communication
- Security
- Scalability

## 2. High-Level Architecture

The application consists of the following layers:

1. Frontend - React and TypeScript.
2. Backend - Python and FastAPI.
3. Database - PostgreSQL.
4. Cache and coordination - Redis.
5. Real-time communication - WebSockets.
6. Background processing - Celery.
7. Infrastructure - Docker and Docker Compose.

## 3. Frontend

The frontend provides separate interfaces for customers and administrators.

Technologies:
- React
- TypeScript
- Vite
- Tailwind CSS
- React Router
- Axios
- TanStack Query

Responsibilities:
- User authentication
- Service discovery
- Joining and leaving queues
- Displaying token status
- Real-time queue updates
- Administrative dashboard

## 4. Backend

The backend is built using FastAPI and follows a modular structure.

Main modules:
- Authentication
- Users
- Services
- Counters
- Queues
- Tokens
- Administration
- Notifications
- Real-time communication
- Analytics

The backend handles business logic, validation, authorization and database operations.

## 5. Database

PostgreSQL is the primary source of truth.

Main entities:
- Users
- Services
- Counters
- Queues
- Queue entries
- Service history

SQLAlchemy will be used for database operations and Alembic for migrations.

## 6. Redis and Background Processing

Redis will support:
- Frequently accessed data caching
- Real-time event distribution
- Background task coordination

Celery will handle asynchronous tasks such as notifications and other non-critical processing.

Redis is not the permanent source of queue data. PostgreSQL remains authoritative.

## 7. Real-Time Communication

WebSockets will deliver live queue updates to connected customers and administrators.

Redis Pub/Sub will help distribute events between application components.

Events may include:
- Token called
- Queue position changed
- Token served
- Token cancelled
- Queue paused or resumed

## 8. Queue Processing and Data Consistency

Queue operations must preserve data consistency.

Important rules:
- A token must not be assigned to multiple counters simultaneously.
- Queue state changes must be validated.
- Critical operations must use database transactions.
- Concurrent queue operations must use appropriate database locking.
- Background jobs must not control critical queue state transitions.

PostgreSQL row-level locking will be used where necessary to prevent conflicting operations.

## 9. Authentication and Security

The application will use:
- JWT-based authentication
- Argon2 password hashing
- Role-based access control
- Input validation
- Protected API endpoints
- Environment variables for secrets

Customer and administrator permissions will be separated.

## 10. Deployment and Infrastructure

Docker will containerize the application components.

Docker Compose will manage local development services:
- Frontend
- Backend
- PostgreSQL
- Redis
- Celery worker

GitHub Actions will be used for automated testing and CI/CD.

## 11. Architecture Decision

QueueWise will initially use a modular monolith instead of microservices.

This approach reduces deployment complexity and makes development manageable for a two-person team while keeping modules logically separated.

Individual services can be extracted in the future if the application genuinely requires it.
