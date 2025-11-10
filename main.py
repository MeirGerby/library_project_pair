from core.library import Library
from core.book import Book
from core.user import User



if __name__ == '__main__':
    library = Library()
    user = User('Meir', 211840)
    book = Book('harry poter', 'J.K Roling', 1234)
    library.add_book(book)
    library.add_user(user)
    library.borrow_book(user, book)
    library.return_book(user, book)
    library.list_available_books()
    library.search_book('harry poter', 'J.K Roling')




