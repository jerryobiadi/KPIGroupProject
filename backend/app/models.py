# backend/models.py

from sqlalchemy import Column, String, Enum, Integer, Numeric, Date, ForeignKey, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base
import uuid
from enum import Enum as PyEnum


# ─────────────────────────────────────────
# User Roles
# ─────────────────────────────────────────
class Role(PyEnum):
    admin = "admin"
    supervisor = "supervisor"
    intern = "intern"


# ─────────────────────────────────────────
# Users Table
# ─────────────────────────────────────────
class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(Enum(Role), nullable=False)
    department = Column(String, nullable=True)

    supervisor_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=True
    )

    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)


# ─────────────────────────────────────────
# KPI Templates
# ─────────────────────────────────────────
class KpiTemplate(Base):
    __tablename__ = "kpi_templates"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    description = Column(Text)

    weight_percent = Column(Integer)
    is_standard = Column(Boolean, default=True)

    created_by = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id")
    )


# ─────────────────────────────────────────
# Intern KPI Assignment
# ─────────────────────────────────────────
class InternKpi(Base):
    __tablename__ = "intern_kpis"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    kpi_template_id = Column(
        UUID(as_uuid=True),
        ForeignKey("kpi_templates.id"),
        nullable=True
    )

    custom_name = Column(String, nullable=True)
    target_value = Column(Numeric)
    weight = Column(Integer)
    period = Column(String)  # weekly / monthly

    assigned_by = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id")
    )