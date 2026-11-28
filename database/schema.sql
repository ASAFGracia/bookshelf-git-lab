PRAGMA foreign_keys = ON;

CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL
);

CREATE TABLE copies (
    id INTEGER PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES books(id)
);

CREATE TABLE readers (
    id INTEGER PRIMARY KEY,
    card_number TEXT NOT NULL UNIQUE
);

CREATE TABLE reservations (
    id INTEGER PRIMARY KEY,
    reader_id INTEGER NOT NULL REFERENCES readers(id),
    copy_id INTEGER NOT NULL REFERENCES copies(id),
    expires_at TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('active', 'cancelled', 'expired', 'issued'))
);

CREATE UNIQUE INDEX one_active_reservation_per_copy
    ON reservations(copy_id) WHERE status = 'active';
