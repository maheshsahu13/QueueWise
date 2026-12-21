# QueueWise - Database Design

## 1. Overview

QueueWise uses PostgreSQL as its primary relational database.

SQLAlchemy will be used as the ORM and Alembic will manage database migrations.

The database is designed to maintain reliable queue operations, user information, service configurations and token history.

## 2. Main Entities

The initial database will contain the following entities:

1. Users
2. Services
3. Counters
4. Queues
5. Queue Entries
6. Service History

## 3. Users Table

Stores customer and administrator account information.

Fields:
- id: Primary key
- full_name: User's full name
- email: Unique email address
- password_hash: Hashed password
- role: CUSTOMER or ADMIN
- is_active: Account status
- created_at: Account creation timestamp
- updated_at: Last update timestamp

## 4. Services Table

Stores the services offered by an organization.

Fields:
- id: Primary key
- name: Service name
- description: Service description
- is_active: Service availability
- average_service_time: Estimated service duration
- created_at: Creation timestamp

Examples:
- Document verification
- Fee payment
- General consultation

## 5. Counters Table

Represents service counters operated by administrators.

Fields:
- id: Primary key
- name: Counter name or number
- service_id: Foreign key referencing Services
- assigned_admin_id: Foreign key referencing Users
- is_active: Counter availability
- created_at: Creation timestamp

## 6. Queues Table

Represents a queue associated with a service.

Fields:
- id: Primary key
- service_id: Foreign key referencing Services
- queue_date: Date of the queue
- status: ACTIVE, PAUSED or CLOSED
- created_at: Creation timestamp

## 7. Queue Entries Table

Stores customer tokens and their queue status.

Fields:
- id: Primary key
- token_number: Displayable token number
- queue_id: Foreign key referencing Queues
- user_id: Foreign key referencing Users
- status: WAITING, CALLED, SERVED, CANCELLED or SKIPPED
- joined_at: Time of joining
- called_at: Time the token was called
- completed_at: Time the token was completed

Important constraints:
- Each queue must have unique token numbers.
- A customer must not receive duplicate active entries in the same queue.
- Queue state transitions must be validated.
- Concurrent operations must be protected using database transactions and locking.

## 8. Service History Table

Stores completed and skipped service records for reporting and analytics.

Fields:
- id: Primary key
- queue_entry_id: Foreign key referencing Queue Entries
- counter_id: Foreign key referencing Counters
- admin_id: Foreign key referencing Users
- started_at: Service start timestamp
- ended_at: Service end timestamp
- outcome: SERVED or SKIPPED

## 9. Entity Relationships

- One user can have many queue entries.
- One service can have many counters.
- One service can have many queues.
- One queue can have many queue entries.
- One queue entry belongs to one user.
- One counter can process many service history records.
- One queue entry can have service history records.

## 10. Database Integrity

The following rules must be enforced:

- Email addresses must be unique.
- Foreign keys must reference valid records.
- Token numbers must be unique within their queue.
- Required fields must not be NULL.
- Queue state changes must be validated.
- Critical queue operations must run inside transactions.
- Appropriate indexes must be created for frequently queried fields.

## 11. Important Indexes

Initial indexes will include:

- Users.email
- QueueEntries.queue_id
- QueueEntries.user_id
- QueueEntries.status
- QueueEntries.joined_at
- Counters.service_id
- Queues.service_id

Additional indexes will be introduced based on query performance.

## 12. Future Improvements

Potential future additions:

- Organizations and branches
- Multiple locations
- Appointment scheduling
- QR-based token generation
- Detailed analytics
- Notification preferences
