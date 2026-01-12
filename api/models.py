from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column
from sqlalchemy.sql import func

from utils import camel_to_snake_case


class Base(DeclarativeBase):
    @declared_attr.directive
    def __tablename__(cls):
        return camel_to_snake_case(cls.__name__) + "s"


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class Song(TimestampMixin, Base):
    id: Mapped[UUID] = mapped_column(default=uuid4, primary_key=True)
    title: Mapped[str]
    content: Mapped[str]
    artist: Mapped[str | None] = mapped_column(nullable=True)
    key: Mapped[str | None] = mapped_column(nullable=True)
    bpm: Mapped[int | None] = mapped_column(nullable=True)
