class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"Confirmation: You have borrowed '{self.title}' by {self.author}.")
        else:
            print(f"Sorry, '{self.title}' is currently borrowed.")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"Confirmation: You have returned '{self.title}' by {self.author}.")
        else:
            print(f"'{self.title}' was not borrowed.")


# Create at least 3 Book objects
book1 = Book("1984", "George Orwell")
book2 = Book("To Kill a Mockingbird", "Harper Lee")
book3 = Book("The Great Gatsby", "F. Scott Fitzgerald")

# Demonstrate borrowing books
book1.borrow()
book2.borrow()

# Demonstrate trying to borrow an already borrowed book
book1.borrow()

# Demonstrate returning books
book1.return_book()

# Check status of each book
print(f"\n'{book1.title}' borrowed status: {book1.is_borrowed}")
print(f"'{book2.title}' borrowed status: {book2.is_borrowed}")
print(f"'{book3.title}' borrowed status: {book3.is_borrowed}")
