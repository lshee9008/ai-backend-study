"""
문서 API의 요청 및 응답 데이터 구조를 정의하는 파일
Pydantic을 이용해 데이터 형식과 유효성을 검증한다.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# 문서 생성 요청
class DocumentCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    source_type: str
    file_path: str
    content_hash: str | None = None


# 문서 수정 요청
class DocumentUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    status: str | None = None


# 문서 응답
class DocumentResponse(BaseModel):
    id: int
    title: str
    source_type: str
    file_path: str
    content_hash: str | None
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)