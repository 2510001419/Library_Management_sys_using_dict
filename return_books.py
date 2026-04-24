from utils import issue_books, books

def return_book():
    book_name = input("Enter book name: ").upper()
    if book_name in issue_books:
        del issue_books[book_name]
        books[book_name] = "Available"
        print("Book returned")
    else:
        print("no book of this name was issued.")