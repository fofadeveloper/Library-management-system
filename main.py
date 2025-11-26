"""
Main program: Complete testing of the library management system
"""


import random
from people import Member, Librarian, Admin
from books import Book


# Create some books
b1 = Book("1984", "George Orwell", 3)
b2 = Book("The Alchemist", "Paulo Coelho", 2)
books = [b1, b2]

# Create Members
m1 = Member("Ali", "Karimi", "ali@example.com", "M001")
m2 = Member("Sara", "Ahmadi", "sara@example.com", "M002")
members = [m1, m2]

# Create librarian and admin
librarian = Librarian("Nima", "Rahmani", "nima@example.com", "L101")
admin = Admin("Fatemeh", "Rostami", "fatemeh@example.com")

# Admin privileges
admin.privileges.show_privileges()

# Borrowing books
b1.borrow()
b1.borrow()
b1.borrow()
b1.borrow()     # Should say no copies available

# Random free book winner
winner = random.choice(members)
print(f"Free book winner: {winner.first_name} {winner.last_name}")

# Member borrows book
m1.borrow_books()
print(f"{m1.first_name} borrowed books: {m1.borrowed_books}")
