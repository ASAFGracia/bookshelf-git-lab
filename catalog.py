"""Учебный прототип поиска по каталогу."""

def search_catalog(books, query):
    term = query.strip().casefold()
    if not term:
        return []
    return [
        book for book in books
        if term in book["title"].casefold() or term in book["author"].casefold()
    ]
