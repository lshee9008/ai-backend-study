"""
documents 테이블을 표현하는 SQLAlchemy ORM 모델
PostgreSQL의 기존 테이블 구조와 일치해야 한다.
"""

from datetime import datetime
from sqlalchemy import Text

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Identity,
    String,
    Text,
    DateTime,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Document(Base):

    __tablename__ = "documents"

    __table_args__ = (
        CheckConstraint(
            "source_type IN ('pdf', 'txt', 'docx')",
            name="documents_source_type_check",
        ),
        CheckConstraint(
            "status IN ('pending', 'processing', 'completed', 'failed')",
            name="documents_status_check",
        ),
    )

    # 기본키
    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )

    # 문서 제목
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    # 문서 종류
    source_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    # 파일 경로
    file_path: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    # 문서 중복 확인용 해시
    content_hash: Mapped[str | None] = mapped_column(
        String(64),
        unique=True,
        nullable=True,
    )

    # 문서 처리 상태
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="pending",
        server_default="pending",
    )

    # 생성 시간
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    # 수정 시간
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
    
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )