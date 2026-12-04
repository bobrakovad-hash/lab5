def add_book(books, title, author, genre, year):
    books.append({"title": title, "author": author,
                  "genre": genre, "year": int(year), "read": False})
def remove_book(books, title):
    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            return True
    return False
def mark_read(books, title):
    for book in books:
        if book["title"].lower() == title.lower():
            book["read"] = True
            return True
    return False
def get_read_titles(books):
    return [b["title"] for b in books if b["read"]]
def get_books_by_genre(books, genre):
    return [b for b in books if b["genre"].lower() == genre.lower() and b["read"]]
def get_titles(books):
    return [b["title"] for b in books]
def search_books(books, query):
    if not query.strip():
        return []
    q = query.lower()
    return [b for b in books if q in b["title"].lower() or q in b["author"].lower()]
