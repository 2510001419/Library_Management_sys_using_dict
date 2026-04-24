from utils import books

def add():
    book_name = input("Enter the Book name to add: ").upper()
    books.update({book_name: "Available"})
    print(f"Book Added: {book_name}")