import json
import pytest
import storage
def test_save_and_load(tmp_path):
    books = [{"title": "А", "author": "Б", "genre": "В", "year": 2000, "read": True}]
    path = str(tmp_path / "books.json")
    storage.save_books(books, path)
    assert storage.load_books(path) == books
def test_load_no_file(tmp_path):
    assert storage.load_books(str(tmp_path / "x.json")) == []
@pytest.mark.parametrize("data", [[], [], [{"title": "А", "author": "Б",
                                            "genre": "В", "year": 1, "read": False}]])
def test_save_load_param(tmp_path, data):
    path = str(tmp_path / "books.json")
    storage.save_books(data, path)
    assert storage.load_books(path) == data
@pytest.mark.parametrize("bad", ["{abc", "[1,", "текст"])
def test_load_invalid_json(tmp_path, bad):
    path = tmp_path / "bad.json"
    path.write_text(bad, encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        storage.load_books(str(path))
