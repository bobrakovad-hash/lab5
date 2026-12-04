import pytest
import books
SAMPLE = [
    {"title": "Мастер и Маргарита", "author": "Булгаков", "genre": "роман", "year": 1967, "read": True},
    {"title": "Пикник на обочине", "author": "Стругацкие", "genre": "фантастика", "year": 1972, "read": False},
    {"title": "Обитаемый остров", "author": "Стругацкие", "genre": "фантастика", "year": 1973, "read": True},
]
@pytest.mark.parametrize("books_list, expected", [
    ([], []),
    (SAMPLE, ["Мастер и Маргарита", "Обитаемый остров"]),
])
def test_read_titles(books_list, expected):
    assert books.get_read_titles(books_list) == expected
@pytest.mark.parametrize("genre, expected", [
    ("фантастика", ["Обитаемый остров"]),
    ("роман", ["Мастер и Маргарита"]),
    ("драма", []),
])
def test_by_genre(genre, expected):
    result = books.get_books_by_genre(SAMPLE, genre)
    assert [b["title"] for b in result] == expected
@pytest.mark.parametrize("books_list, expected", [
    ([], []),
    (SAMPLE, ["Мастер и Маргарита", "Пикник на обочине", "Обитаемый остров"]),
])
def test_titles(books_list, expected):
    assert books.get_titles(books_list) == expected
@pytest.mark.parametrize("query, expected", [
    ("Стругацкие", ["Пикник на обочине", "Обитаемый остров"]),
    ("остров", ["Обитаемый остров"]),
    ("МАРГАРИТА", ["Мастер и Маргарита"]),
    ("нет такой книги", []),
    ("", []),
])
def test_search(query, expected):
    result = books.search_books(SAMPLE, query)
    assert [b["title"] for b in result] == expected
def test_search_empty_result():
    assert books.search_books(SAMPLE, "запрос без совпадений") == []
