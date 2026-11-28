import json
import unittest
from pathlib import Path

from catalog import search_catalog

BOOKS = json.loads(Path(__file__).with_name("catalog.json").read_text(encoding="utf-8"))


class CatalogSearchTest(unittest.TestCase):
    def test_partial_title(self):
        self.assertEqual([book["id"] for book in search_catalog(BOOKS, "белые")], [2])

    def test_author_ignoring_case(self):
        self.assertEqual([book["id"] for book in search_catalog(BOOKS, "ПУШКИН")], [1, 3])

    def test_blank_query(self):
        self.assertEqual(search_catalog(BOOKS, "   "), [])

    def test_unknown_book(self):
        self.assertEqual(search_catalog(BOOKS, "неизвестная книга"), [])
