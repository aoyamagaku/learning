class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True


class Library:
    def __init__(self,):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def give_book(self, title):
        book = self.find_book(title)
        if book and book.is_available:
            book.is_available = False
            return True
        return False

    def return_book(self, title):
        book = self.find_book(title)
        if book is not None:
            if not book.is_available:
                book.is_available = True
                return True
        return False