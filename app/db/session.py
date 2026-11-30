"""
PostgreSQL 연결 및 SQLAlchemy 세션 관리 파일
Engine은 DB 연결 풀을 관리하고,
Session은 실제 DB 작업을 수행한다.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings


# 데이터베이스 연결 객체
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
)


# DB 세션 생성기
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)


# 모든 모델이 상속받을 기본 클래스
class Base(DeclarativeBase):
    pass


# FastAPI에서 사용할 DB 세션 의존성
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()