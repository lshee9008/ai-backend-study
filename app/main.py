"""
FastAPI 애플리케이션 진입점
각 라우터를 등록하고 API 서버를 실행한다.
"""

from fastapi import FastAPI

from app.routers import documents


app = FastAPI(
    title="Document Q&A Agent API",
    description="문서 기반 Q&A 에이전트 백엔드 API",
    version="1.0.0",
)


# 문서 API 등록
app.include_router(documents.router)


@app.get("/")
def root():
    return {
        "message": "Document Q&A Agent API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }