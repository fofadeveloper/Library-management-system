"""
Books Module: Includes book classes and inventory management
"""


class Book:
    """Modeling a book"""

    def __init__(self, title, author, total_copies):
        self.title = title
        self.author = author
        self.total_copies = total_copies

    def borrow(self):
        """Reduce available copies when borrowing."""
        if self.total_copies > 0:
            self.total_copies -= 1
            print(f"Borrowed '{self.title}'")
        else:
            print("No copies available.")

    def return_book(self):
        """Increase available copies."""
        self.total_copies += 1
        print(f"Returned '{self.title}'.")
