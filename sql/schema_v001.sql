CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

--------------------------------------------------
-- BOOKS
--------------------------------------------------

CREATE TABLE books (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    title TEXT NOT NULL,

    short_title TEXT,

    author TEXT,

    language_code TEXT,

    publication_year INTEGER,

    volume TEXT,

    total_pages INTEGER,

    source_file TEXT,

    created_at TIMESTAMP
        DEFAULT NOW()
);

--------------------------------------------------
-- PAGES
--------------------------------------------------

CREATE TABLE pages (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    book_id UUID NOT NULL,

    page_number INTEGER NOT NULL,

    image_file TEXT,

    ocr_text TEXT,

    translated_text TEXT,

    language_code TEXT,

    created_at TIMESTAMP
        DEFAULT NOW(),

    FOREIGN KEY (book_id)
        REFERENCES books(id)
        ON DELETE CASCADE
);

--------------------------------------------------
-- MAKERS
--------------------------------------------------

CREATE TABLE makers (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    canonical_name TEXT NOT NULL,

    city TEXT,

    region TEXT,

    country TEXT,

    year_start INTEGER,

    year_end INTEGER,

    notes TEXT
);

--------------------------------------------------
-- MAKER ALIASES
--------------------------------------------------

CREATE TABLE maker_aliases (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    maker_id UUID NOT NULL,

    alias_name TEXT NOT NULL,

    FOREIGN KEY (maker_id)
        REFERENCES makers(id)
        ON DELETE CASCADE
);

--------------------------------------------------
-- BOOK ENTRIES
--------------------------------------------------

CREATE TABLE entries (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    maker_id UUID,

    page_id UUID NOT NULL,

    raw_text TEXT,

    translated_text TEXT,

    confidence NUMERIC,

    created_at TIMESTAMP
        DEFAULT NOW(),

    FOREIGN KEY (maker_id)
        REFERENCES makers(id),

    FOREIGN KEY (page_id)
        REFERENCES pages(id)
        ON DELETE CASCADE
);

--------------------------------------------------
-- MARK IMAGES
--------------------------------------------------

CREATE TABLE marks (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    entry_id UUID,

    page_id UUID NOT NULL,

    crop_file TEXT,

    image_hash TEXT,

    qdrant_point_id BIGINT,

    created_at TIMESTAMP
        DEFAULT NOW(),

    FOREIGN KEY (entry_id)
        REFERENCES entries(id),

    FOREIGN KEY (page_id)
        REFERENCES pages(id)
        ON DELETE CASCADE
);

--------------------------------------------------
-- TRANSLATIONS
--------------------------------------------------

CREATE TABLE translations (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    page_id UUID,

    original_language TEXT,

    translated_language TEXT,

    original_text TEXT,

    translated_text TEXT,

    FOREIGN KEY (page_id)
        REFERENCES pages(id)
        ON DELETE CASCADE
);