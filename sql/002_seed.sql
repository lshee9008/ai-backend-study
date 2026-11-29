-- ==========================================
-- 1. documents: 문서 1,000건 생성
-- ==========================================

INSERT INTO documents (
    title,
    source_type,
    file_path,
    content_hash,
    status
)
SELECT
    '학습 문서 ' || g || '.pdf',
    'pdf',
    '/documents/document_' || g || '.pdf',
    MD5('document-' || g),
    'completed'
FROM generate_series(1, 1000) AS g;


-- ==========================================
-- 2. chunks: 청크 100,000건 생성
-- 문서 하나당 청크 100개
-- ==========================================

INSERT INTO chunks (
    document_id,
    chunk_index,
    content,
    token_count,
    page_number
)
SELECT
    ((g - 1) / 100) + 1,
    (g - 1) % 100,
    '이것은 ' || g || '번째 청크의 학습 데이터입니다.',
    100 + (g % 300),
    (g - 1) % 1000 + 1
FROM generate_series(1, 100000) AS g;


-- ==========================================
-- 3. questions: 질문 10,000건 생성
-- ==========================================

INSERT INTO questions (
    question,
    answer,
    status,
    model_name
)
SELECT
    '테스트 질문 ' || g,
    '테스트 답변 ' || g,
    'completed',
    'gpt-4o-mini'
FROM generate_series(1, 10000) AS g;


-- ==========================================
-- 4. question_chunks: 연결 데이터 30,000건
-- 질문 하나당 검색 청크 3개
-- ==========================================

INSERT INTO question_chunks (
    question_id,
    chunk_id,
    retrieval_rank,
    retrieval_score,
    search_method
)
SELECT
    ((g - 1) / 3) + 1,
    ((g - 1) * 3 % 100000) + 1,
    ((g - 1) % 3) + 1,
    1.0 - ((g - 1) % 100) / 100.0,
    'hybrid'
FROM generate_series(1, 30000) AS g;


-- ==========================================
-- 5. 통계 정보 갱신
-- ==========================================

ANALYZE documents;
ANALYZE chunks;
ANALYZE questions;
ANALYZE question_chunks;