from enum import Enum as PyEnum

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Enum as SQLEnum,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.orm import relationship

from .database import Base


# ============================================================
# ENUMS
# ============================================================

class UserRole(PyEnum):
    CUSTOMER = "CUSTOMER"
    ADMIN = "ADMIN"


class QueueStatus(PyEnum):
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    CLOSED = "CLOSED"


class QueueEntryStatus(PyEnum):
    WAITING = "WAITING"
    CALLED = "CALLED"
    SERVED = "SERVED"
    CANCELLED = "CANCELLED"
    SKIPPED = "SKIPPED"


class ServiceHistoryOutcome(PyEnum):
    SERVED = "SERVED"
    SKIPPED = "SKIPPED"


# ============================================================
# 1. USER MODEL
# ============================================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    role = Column(
        SQLEnum(UserRole, name="user_role"),
        nullable=False,
        default=UserRole.CUSTOMER,
    )

    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    queue_entries = relationship(
        "QueueEntry",
        back_populates="user",
    )

    assigned_counters = relationship(
        "Counter",
        back_populates="assigned_admin",
        foreign_keys="Counter.assigned_admin_id",
    )

    service_history_records = relationship(
        "ServiceHistory",
        back_populates="admin",
        foreign_keys="ServiceHistory.admin_id",
    )


# ============================================================
# 2. SERVICE MODEL
# ============================================================

class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    average_service_time = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    counters = relationship(
        "Counter",
        back_populates="service",
    )

    queues = relationship(
        "Queue",
        back_populates="service",
    )


# ============================================================
# 3. COUNTER MODEL
# ============================================================

class Counter(Base):
    __tablename__ = "counters"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    service_id = Column(
        Integer,
        ForeignKey("services.id"),
        nullable=False,
        index=True,
    )

    assigned_admin_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True,
    )

    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    service = relationship(
        "Service",
        back_populates="counters",
    )

    assigned_admin = relationship(
        "User",
        back_populates="assigned_counters",
        foreign_keys=[assigned_admin_id],
    )

    service_history_records = relationship(
        "ServiceHistory",
        back_populates="counter",
    )


# ============================================================
# 4. QUEUE MODEL
# ============================================================

class Queue(Base):
    __tablename__ = "queues"

    id = Column(Integer, primary_key=True)

    service_id = Column(
        Integer,
        ForeignKey("services.id"),
        nullable=False,
        index=True,
    )

    queue_date = Column(Date, nullable=False)

    status = Column(
        SQLEnum(QueueStatus, name="queue_status"),
        nullable=False,
        default=QueueStatus.ACTIVE,
    )

    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    service = relationship(
        "Service",
        back_populates="queues",
    )

    entries = relationship(
        "QueueEntry",
        back_populates="queue",
    )


# ============================================================
# 5. QUEUE ENTRY MODEL
# ============================================================

class QueueEntry(Base):
    __tablename__ = "queue_entries"

    id = Column(Integer, primary_key=True)
    token_number = Column(Integer, nullable=False)

    queue_id = Column(
        Integer,
        ForeignKey("queues.id"),
        nullable=False,
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    status = Column(
        SQLEnum(QueueEntryStatus, name="queue_entry_status"),
        nullable=False,
        default=QueueEntryStatus.WAITING,
    )

    joined_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    called_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        UniqueConstraint(
            "queue_id",
            "token_number",
            name="uq_queue_token_number",
        ),
        Index("ix_queue_entries_queue_id", "queue_id"),
        Index("ix_queue_entries_user_id", "user_id"),
        Index("ix_queue_entries_status", "status"),
        Index("ix_queue_entries_joined_at", "joined_at"),
        Index(
            "uq_active_queue_entry_per_user",
            "queue_id",
            "user_id",
            unique=True,
            postgresql_where=text("status IN ('WAITING', 'CALLED')"),
        ),
    )

    queue = relationship(
        "Queue",
        back_populates="entries",
    )

    user = relationship(
        "User",
        back_populates="queue_entries",
    )

    service_history_records = relationship(
        "ServiceHistory",
        back_populates="queue_entry",
    )


# ============================================================
# 6. SERVICE HISTORY MODEL
# ============================================================

class ServiceHistory(Base):
    __tablename__ = "service_history"

    id = Column(Integer, primary_key=True)

    queue_entry_id = Column(
        Integer,
        ForeignKey("queue_entries.id"),
        nullable=False,
    )

    counter_id = Column(
        Integer,
        ForeignKey("counters.id"),
        nullable=False,
    )

    admin_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    started_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    ended_at = Column(DateTime(timezone=True), nullable=False)

    outcome = Column(
        SQLEnum(ServiceHistoryOutcome, name="service_history_outcome"),
        nullable=False,
    )

    queue_entry = relationship(
        "QueueEntry",
        back_populates="service_history_records",
    )

    counter = relationship(
        "Counter",
        back_populates="service_history_records",
    )

    admin = relationship(
        "User",
        back_populates="service_history_records",
        foreign_keys=[admin_id],
    )
