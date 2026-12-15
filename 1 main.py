  
class Library:
    def __init__(self, book_name, author, available_copies):
        self.__book_name = book_name
        self.__author = author
        self.__available_copies = available_copies

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print("Book borrowed successfully!")
        else:
            print("Sorry! No copies available.")

    def return_book(self):
        self.__available_copies += 1
        print("Book returned successfully!")

    def get_available_copies(self):
        return self.__available_copies


# Creating an object
book1 = Library("Python Programming", "Guido van Rossum", 3)

# Display available copies
print("Available Copies:", book1.get_available_copies())

# Borrow a book
book1.borrow_book()
print("Available Copies:", book1.get_available_copies())

# Return a book
book1.return_book()
print("Available Copies:", book1.get_available_copies())
