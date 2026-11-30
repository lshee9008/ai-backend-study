"""
문서 CRUD API를 담당하는 라우터
PostgreSQL에 저장된 문서를 생성, 조회, 수정, 삭제한다.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.document import Document
from app.schemas.document import (
    DocumentCreate,
    DocumentUpdate,
    DocumentResponse,
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


# ======================================
# CREATE: 문서 등록
# ======================================

@router.post(
    "",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_document(
    data: DocumentCreate,
    db: Session = Depends(get_db),
):

    document = Document(**data.model_dump())

    try:
        db.add(document)
        db.commit()
        db.refresh(document)

        return document

    except Exception:
        db.rollback()
        raise


# ======================================
# READ: 전체 문서 조회
# ======================================

@router.get(
    "",
    response_model=list[DocumentResponse],
)
def get_documents(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):

    stmt = (
        select(Document)
        .order_by(Document.id.desc())
        .offset(skip)
        .limit(min(limit, 100))
    )

    return db.scalars(stmt).all()


# ======================================
# READ: 특정 문서 조회
# ======================================

@router.get(
    "/{document_id}",
    response_model=DocumentResponse,
)
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
):

    document = db.get(Document, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="문서를 찾을 수 없습니다.",
        )

    return document


# ======================================
# UPDATE: 문서 수정
# ======================================

@router.patch(
    "/{document_id}",
    response_model=DocumentResponse,
)
def update_document(
    document_id: int,
    data: DocumentUpdate,
    db: Session = Depends(get_db),
):

    document = db.get(Document, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="문서를 찾을 수 없습니다.",
        )

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(document, key, value)

    try:
        db.commit()
        db.refresh(document)

        return document

    except Exception:
        db.rollback()
        raise


# ======================================
# DELETE: 문서 삭제
# ======================================

@router.delete(
    "/{document_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
):

    document = db.get(Document, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="문서를 찾을 수 없습니다.",
        )

    try:
        db.delete(document)
        db.commit()

    except Exception:
        db.rollback()
        raise