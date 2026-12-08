import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Book:
    title: str
    author: str
    borrower: str = ""

    @property
    def is_free(self):
        return not self.borrower


class Library:
    def __init__(self, path="library.json"):
        self.path = Path(path)
        self.books = []

        if self.path.exists():
            self.books = [Book(**data) for data in json.loads(self.path.read_text())]

    def save(self):
        data = [asdict(book) for book in self.books]
        self.path.write_text(json.dumps(data, indent=2))

    def find(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def add(self, title, author):
        if self.find(title):
            return "That book is already here."
        self.books.append(Book(title, author))
        self.save()
        return "Book added."

    def lend(self, title, name):
        book = self.find(title)
        if not book:
            return "We don't have that book."
        if not book.is_free:
            return f"Sorry, {book.borrower} has it right now."
        book.borrower = name
        self.save()
        return f"{book.title} is now with {name}."

    def take_back(self, title):
        book = self.find(title)
        if not book or book.is_free:
            return "That book was not borrowed."
        book.borrower = ""
        self.save()
        return "Thanks for returning it."


def main():
    library = Library()

    while True:
        print("\n1. List  2. Add  3. Borrow  4. Return  5. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            if not library.books:
                print("The shelves are empty.")
            for book in library.books:
                status = "available" if book.is_free else f"with {book.borrower}"
                print(f"{book.title} by {book.author} ({status})")
        elif choice == "2":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            if title and author:
                print(library.add(title, author))
            else:
                print("Both title and author are needed.")
        elif choice == "3":
            title = input("Title: ").strip()
            name = input("Your name: ").strip()
            if name:
                print(library.lend(title, name))
            else:
                print("A name is needed.")
        elif choice == "4":
            print(library.take_back(input("Title: ").strip()))
        elif choice == "5":
            break
        else:
            print("Pick a number from 1 to 5.")


if __name__ == "__main__":
    main()
