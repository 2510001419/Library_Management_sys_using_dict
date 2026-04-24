from utils import books, issue_books

def issue():
    book_name = input("Enter book name: ").upper()
    if book_name in books and books.get(book_name) == "Available":
        books[book_name] = "Issued"
        issue_books[book_name] = "Issued"
        print("Book assigned successfully")
    else:
        print("Book not available")