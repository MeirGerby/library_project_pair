from core.book import Book
class User:
    def __init__(self,name:str,user_id:int):
        self.name: str = name
        self.user_id: int = user_id
        self.borrowed_books: list[Book] = []

