CREATE TABLE documents (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    title VARCHAR(255) NOT NULL,

    source_type VARCHAR(20) NOT NULL
        CHECK (source_type IN ('pdf', 'txt', 'docx')),

    file_path TEXT NOT NULL,

    content_hash VARCHAR(64) UNIQUE,

    status VARCHAR(20) NOT NULL DEFAULT 'pending'
        CHECK (status IN ('pending', 'processing', 'completed', 'failed')),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE chunks (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    document_id BIGINT NOT NULL,

    chunk_index INTEGER NOT NULL,

    content TEXT NOT NULL,

    token_count INTEGER NOT NULL DEFAULT 0
        CHECK (token_count >= 0),

    page_number INTEGER
        CHECK (page_number IS NULL OR page_number > 0),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_chunks_document
        FOREIGN KEY (document_id)
        REFERENCES documents(id)
        ON DELETE CASCADE,

    CONSTRAINT uq_document_chunk
        UNIQUE (document_id, chunk_index)
);

CREATE TABLE questions (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    question TEXT NOT NULL,

    answer TEXT,

    status VARCHAR(20) NOT NULL DEFAULT 'pending'
        CHECK (status IN ('pending', 'completed', 'failed')),

    model_name VARCHAR(100),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE question_chunks (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    question_id BIGINT NOT NULL,

    chunk_id BIGINT NOT NULL,

    retrieval_rank INTEGER NOT NULL
        CHECK (retrieval_rank > 0),

    retrieval_score DOUBLE PRECISION,

    search_method VARCHAR(20) NOT NULL
        CHECK (search_method IN ('vector', 'bm25', 'hybrid')),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_question_chunks_question
        FOREIGN KEY (question_id)
        REFERENCES questions(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_question_chunks_chunk
        FOREIGN KEY (chunk_id)
        REFERENCES chunks(id)
        ON DELETE RESTRICT,

    CONSTRAINT uq_question_chunk
        UNIQUE (question_id, chunk_id)
);


-- 테이블을 만들었다고 끝이 아님, 데이터가 많아졌을 때 검색 속도를 높이기 위해 인덱스를 설정해야 함

-- 특정 문서의 청크 조회
CREATE INDEX idx_chunks_document_id
ON chunks(document_id);

-- 특정 질문의 검색 출처 조회
CREATE INDEX idx_question_chunks_question_id
ON question_chunks(question_id);

-- 특정 청크가 사용된 질문 조회
CREATE INDEX idx_question_chunks_chunk_id
ON question_chunks(chunk_id);

-- 최근 질문 조회
CREATE INDEX idx_questions_created_at
ON questions(created_at DESC);