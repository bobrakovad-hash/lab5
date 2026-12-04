import books
import storage
MENU = """
1 - показать все
2 - добавить книгу
3 - отметить прочитанной
4 - удалить книгу
5 - прочитанные книги
6 - книги жанра
7 - поиск
0 - выход
"""
def print_books(books_list):
    if not books_list:
        print("Список пуст")
        return
    for i, b in enumerate(books_list, 1):
        mark = "+" if b["read"] else "-"
        print(f"{i}. {mark} {b['title']} — {b['author']} ({b['genre']}, {b['year']})")
def main():
    books_list = storage.load_books()
    while True:
        print(MENU)
        choice = input("> ").strip()
        if choice == "0":
            storage.save_books(books_list)
            print("Сохранено")
            break
        elif choice == "1":
            print_books(books_list)
        elif choice == "2":
            title = input("Название: ")
            author = input("Автор: ")
            genre = input("Жанр: ")
            year = int(input("Год: "))
            books.add_book(books_list, title, author, genre, year)
        elif choice == "3":
            if not books.mark_read(books_list, input("Название: ")):
                print("Не найдено")
        elif choice == "4":
            if not books.remove_book(books_list, input("Название: ")):
                print("Не найдено")
        elif choice == "5":
            for t in books.get_read_titles(books_list):
                print("-", t)
        elif choice == "6":
            for t in books.get_titles(books.get_books_by_genre(books_list, input("Жанр: "))):
                print("-", t)
        elif choice == "7":
            print_books(books.search_books(books_list, input("Что искать: ")))
if __name__ == "__main__":
    main()
