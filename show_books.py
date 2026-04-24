from utils import books

def show():
    if not books:
        print("No books available")
    else:
        for book, status in books.items():
            print(f"{book}: {status}")