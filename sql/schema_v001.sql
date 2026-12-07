-- ============================================================
-- HallmarkSearch
-- Schema Version 001
--
-- Purpose:
-- Multilingual firearms-maker and hallmark research database
--
-- PostgreSQL is the system of record.
-- Qdrant is used only for vector/image search.
-- ============================================================


CREATE EXTENSION IF NOT EXISTS "uuid-ossp";


-- ============================================================
-- BOOKS
-- ============================================================

CREATE TABLE books (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    title TEXT NOT NULL,

    short_title TEXT,

    author TEXT,

    language_code VARCHAR(10),

    publication_year INTEGER,

    volume TEXT,

    edition TEXT,

    total_pages INTEGER,

    source_file TEXT,

    notes TEXT,

    created_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    updated_at TIMESTAMP NOT NULL
        DEFAULT NOW()
);


-- ============================================================
-- PAGES
-- ============================================================

CREATE TABLE pages (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    book_id UUID NOT NULL,

    page_number INTEGER NOT NULL,

    page_image_file TEXT,

    ocr_text TEXT,

    translated_text TEXT,

    language_code VARCHAR(10),

    created_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    updated_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    CONSTRAINT fk_pages_book
        FOREIGN KEY (book_id)
        REFERENCES books(id)
        ON DELETE CASCADE,

    CONSTRAINT uq_book_page
        UNIQUE (
            book_id,
            page_number
        )
);


-- ============================================================
-- ENTRIES
--
-- Stöckel defines these core elements:
--
-- Name
-- First Name
-- Place
-- District / Region
-- Country
-- Dates
-- Profession
-- Address
-- Family Relations
-- Remarks
-- Sources
-- ============================================================

CREATE TABLE entries (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    page_id UUID NOT NULL,

    surname TEXT NOT NULL,

    given_name TEXT,

    place TEXT,

    district TEXT,

    country TEXT,

    year_earliest INTEGER,

    year_latest INTEGER,

    profession TEXT,

    address TEXT,

    family_relations TEXT,

    remarks TEXT,

    sources TEXT,

    raw_text TEXT,

    translated_text TEXT,

    confidence NUMERIC(5,4),

    created_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    updated_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    CONSTRAINT fk_entries_page
        FOREIGN KEY (page_id)
        REFERENCES pages(id)
        ON DELETE CASCADE
);


-- ============================================================
-- ENTRY ALIASES
--
-- Examples:
--
-- Müller
-- Mueller
-- Muller
--
-- spelling variants
-- OCR corrections
-- alternative name forms
-- ============================================================

CREATE TABLE entry_aliases (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    entry_id UUID NOT NULL,

    alias_name TEXT NOT NULL,

    alias_type TEXT,

    created_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    CONSTRAINT fk_alias_entry
        FOREIGN KEY (entry_id)
        REFERENCES entries(id)
        ON DELETE CASCADE
);


-- ============================================================
-- MARKS
--
-- A single entry may have:
--
-- 0 marks
-- 1 mark
-- many marks
--
-- Image search occurs through Qdrant.
-- PostgreSQL stores the relationship and metadata.
-- ============================================================

CREATE TABLE marks (

    id UUID PRIMARY KEY
        DEFAULT uuid_generate_v4(),

    entry_id UUID NOT NULL,

    crop_file TEXT,

    image_hash TEXT,

    qdrant_point_id BIGINT,

    description TEXT,

    notes TEXT,

    created_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    updated_at TIMESTAMP NOT NULL
        DEFAULT NOW(),

    CONSTRAINT fk_marks_entry
        FOREIGN KEY (entry_id)
        REFERENCES entries(id)
        ON DELETE CASCADE
);


-- ============================================================
-- INDEXES
-- ============================================================

CREATE INDEX idx_entries_surname
    ON entries(surname);

CREATE INDEX idx_entries_place
    ON entries(place);

CREATE INDEX idx_entries_country
    ON entries(country);

CREATE INDEX idx_entries_profession
    ON entries(profession);

CREATE INDEX idx_alias_name
    ON entry_aliases(alias_name);

CREATE INDEX idx_page_number
    ON pages(page_number);