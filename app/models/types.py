"""Custom SQLAlchemy column types.

`GUID` stores UUIDs portably: a native ``UUID`` column on PostgreSQL (Phase 12)
and a ``CHAR(36)`` string everywhere else (SQLite for the MVP). Using UUIDs as
primary keys is what makes the offline-sync engine (Phase 13) possible without a
schema rewrite.
"""

from __future__ import annotations

import uuid

from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.types import CHAR, TypeDecorator


class GUID(TypeDecorator):
    """Platform-independent UUID type stored as a string."""

    impl = CHAR
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == "postgresql":
            return dialect.type_descriptor(PG_UUID(as_uuid=False))
        return dialect.type_descriptor(CHAR(36))

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        return str(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        return str(value)


def new_uuid() -> str:
    return str(uuid.uuid4())
