class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"'{self.title}' by {self.author} - {status}"

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added: '{book.title}' to {self.name}.")

    def list_books(self):
        print(f"\n--- Books in {self.name} ---")
        for book in self.books:
            print(book)
        print("---------------------------\n")

    def borrow_book(self, title):
        book = None
        for i in self.books:
            if i.title == title:
                book = i
        if book:
            if not book.is_borrowed:
                book.is_borrowed = True
                print(f"Book {book.title} is Borrowed Successfully!")
                return True
            else:
                print(f"Book {book.title} is already Borrowed")
                return False
        print(f"Book {title} is not in the Library")
        return False
    

if __name__ == "__main__":
    my_library = Library("City Central Library")
    
    book1 = Book("1984", "George Orwell")
    book2 = Book("To Kill a Mockingbird", "Harper Lee")
    
    my_library.add_book(book1)
    my_library.add_book(book2)
    
    my_library.list_books()

    # Book not borrowed
    my_library.borrow_book("To Kill a Mockingbird")

    # Book already borrowed
    my_library.borrow_book("To Kill a Mockingbird")

    # Book not available
    my_library.borrow_book("Hello")