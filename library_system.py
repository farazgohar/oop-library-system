from abc import ABC, abstractmethod
from typing import List


# -----------------------
# MODELS
# -----------------------

class Book:
    def __init__(self, title: str, author: str):
        self.__title = title
        self.__author = author
        self.__available = True

    def borrow(self):
        if not self.__available:
            raise Exception("Book is already borrowed")
        self.__available = False

    def return_book(self):
        self.__available = True

    def is_available(self) -> bool:
        return self.__available

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author


class Member:
    def __init__(self, name: str):
        self.__name = name
        self.__borrowed_books: List[Book] = []

    def borrow_book(self, book: Book):
        self.__borrowed_books.append(book)

    def return_book(self, book: Book):
        self.__borrowed_books.remove(book)

    def get_name(self):
        return self.__name

    def get_books(self):
        return self.__borrowed_books


# -----------------------
# ABSTRACTION (Fine Policy)
# -----------------------

class FinePolicy(ABC):

    @abstractmethod
    def calculate_fine(self, days_late: int) -> float:
        pass


class StandardFinePolicy(FinePolicy):

    def calculate_fine(self, days_late: int) -> float:
        return days_late * 5


# -----------------------
# COMPOSITION
# -----------------------

class Library:

    def __init__(self, fine_policy: FinePolicy):
        self.__books: List[Book] = []
        self.__members: List[Member] = []
        self.__fine_policy = fine_policy

    def add_book(self, book: Book):
        self.__books.append(book)

    def register_member(self, member: Member):
        self.__members.append(member)

    def borrow_book(self, member: Member, book: Book):

        if not book.is_available():
            raise Exception("Book not available")

        book.borrow()
        member.borrow_book(book)

    def return_book(self, member: Member, book: Book, days_late: int = 0):

        member.return_book(book)
        book.return_book()

        if days_late > 0:
            return self.__fine_policy.calculate_fine(days_late)

        return 0

    def list_books(self):
        return self.__books


# -----------------------
# CLI (INPUT/OUTPUT)
# -----------------------

def main():

    fine_policy = StandardFinePolicy()
    library = Library(fine_policy)

    book1 = Book("Python Basics", "John Smith")
    book2 = Book("OOP in Python", "David Brown")

    library.add_book(book1)
    library.add_book(book2)

    member = Member("Ali")

    library.register_member(member)

    print("Books in Library:")
    for b in library.list_books():
        print(b.get_title(), "-", b.get_author())

    library.borrow_book(member, book1)

    print("Book borrowed:", book1.get_title())

    fine = library.return_book(member, book1, days_late=2)

    print("Book returned")
    print("Fine:", fine)


if __name__ == "__main__":
    main()