from core.book import Book
from core.user import User
import  json


class Library:
    def __init__(self):
        self.books: list[Book] = []
        self.users: list[User] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)


    def add_user(self, user: User) -> None:
        self.users.append(user)

    @staticmethod
    def borrow_book(user: User, book: Book) -> None:
        if book.is_avaklable and user.user_id:
            user.borrowed_books.append(book.isbn)
            book.is_available = False
        return None

    @staticmethod
    def return_book(user: User, book: Book) -> None:
        if book.is_avaklable and user.user_id:
            user.borrowed_books.remove(book.isbn)
            book.is_available = True
        return None

    def list_available_books(self) -> None:
        for book in self.books:
            if book.is_available:
                print(book)
        return  None

    def search_book(self, title, author) -> None:
        for book in self.books:
            if book.title == title or book.author == author:
                print(book)

        return None



