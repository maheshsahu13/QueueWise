# QueueWise - API Design

## 1. Overview

QueueWise uses REST APIs for communication between the frontend and backend.

The backend is built using FastAPI.

Base API URL:

/api/v1

All API requests and responses use JSON unless otherwise specified.

## 2. Authentication

Authentication uses JWT access tokens.

Endpoints:

### Register

POST /api/v1/auth/register

Request:
- full_name
- email
- password

Response:
- user
- access_token
- token_type

### Login

POST /api/v1/auth/login

Request:
- email
- password

Response:
- user
- access_token
- token_type

### Get Current User

GET /api/v1/auth/me

Requires authentication.

Returns the currently authenticated user's information.

## 3. Services

### List Services

GET /api/v1/services

Returns all active services.

### Get Service Details

GET /api/v1/services/{service_id}

Returns service details and availability.

## 4. Customer Queue Operations

### Join Queue

POST /api/v1/queues/{queue_id}/join

Creates a queue entry for the authenticated customer.

Response:
- entry_id
- token_number
- status
- position
- estimated_wait_time

### Get Queue Position

GET /api/v1/queues/{queue_id}/position

Returns:
- token_number
- status
- current_position
- people_ahead
- estimated_wait_time

### Cancel Queue Entry

POST /api/v1/entries/{entry_id}/cancel

Cancels an eligible queue entry.

### Get Queue History

GET /api/v1/entries/history

Returns the authenticated customer's previous queue entries.

## 5. Administrator Operations

All administrator endpoints require administrator authorization.

### Create Service

POST /api/v1/admin/services

### Update Service

PATCH /api/v1/admin/services/{service_id}

### Create Counter

POST /api/v1/admin/counters

### Update Counter

PATCH /api/v1/admin/counters/{counter_id}

### Get Queue Details

GET /api/v1/admin/queues/{queue_id}

Returns queue entries and their current statuses.

### Call Next Customer

POST /api/v1/admin/counters/{counter_id}/call-next

Selects and calls the next eligible waiting customer.

### Skip Customer

POST /api/v1/admin/entries/{entry_id}/skip

Marks an eligible called entry as skipped.

### Mark Customer Served

POST /api/v1/admin/entries/{entry_id}/serve

Marks an eligible called entry as served.

### Pause Queue

POST /api/v1/admin/queues/{queue_id}/pause

### Resume Queue

POST /api/v1/admin/queues/{queue_id}/resume

## 6. Analytics

### Queue Analytics

GET /api/v1/admin/analytics/queues

Returns queue statistics.

### Service Analytics

GET /api/v1/admin/analytics/services

Returns service-level statistics.

## 7. Real-Time Communication

WebSocket endpoint:

/ws/queues/{queue_id}

Authenticated customers and authorized administrators can subscribe to queue updates.

Possible events:

- QUEUE_UPDATED
- TOKEN_CALLED
- TOKEN_SERVED
- TOKEN_SKIPPED
- TOKEN_CANCELLED
- QUEUE_PAUSED
- QUEUE_RESUMED

## 8. Standard Response Structure

Successful response example:

{
  "success": true,
  "message": "Operation completed successfully",
  "data": {}
}

Error response example:

{
  "success": false,
  "message": "An error occurred",
  "error": {
    "code": "RESOURCE_NOT_FOUND"
  }
}

## 9. HTTP Status Codes

- 200: Successful request
- 201: Resource created
- 204: Successful operation without response body
- 400: Invalid request
- 401: Authentication required
- 403: Permission denied
- 404: Resource not found
- 409: Conflicting operation
- 422: Validation error
- 500: Internal server error

## 10. API Security

- JWT authentication for protected endpoints.
- Role-based authorization.
- Request validation using Pydantic.
- Passwords must never be returned in API responses.
- Sensitive configuration must be stored in environment variables.
- WebSocket connections must also enforce authentication and authorization.

## 11. API Development Rules

- Use consistent naming conventions.
- Use appropriate HTTP methods.
- Validate all incoming data.
- Return meaningful error messages.
- Document endpoints using FastAPI OpenAPI support.
- Keep business logic outside route handlers.
- Use database transactions for critical queue operations.

## 12. Future API Improvements

- Pagination and filtering.
- Rate limiting.
- Notification preferences.
- QR-based token verification.
- Organization and branch management.
- Appointment scheduling.
