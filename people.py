"""
People module: Classes for library system people
"""


class Person:
    """Modeling a person by name and email"""

    def __init__(self, first_name, last_name, email):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email

    def describe_person(self):
        """Print Person's details."""
        print(
            f"{self.first_name.title()} {self.last_name.title()} - Email: {self.email}")


class Member(Person):
    """Library member modeling"""

    def __init__(self, first_name, last_name, email, member_id):
        super().__init__(first_name, last_name, email)
        self.member_id = member_id
        self.borrowed_books = 0

    def borrow_books(self):
        """Increase borrowed books count."""
        self.borrowed_books += 1

    def reset_borrowed(self):
        """Reset borrowed book count"""
        self.borrowed_books = 0


class Librarian(Person):
    """Librarian modeling"""

    def __init__(self, first_name, last_name, email, employee_id):
        super().__init__(first_name, last_name, email)
        self.employee_id = employee_id


class Privileges:
    """System administrator permissions"""

    def __init__(self):
        self.privileges = [
            "Add books",
            "Remove books",
            "Remove members"
        ]

    def show_privileges(self):
        """Print all admin privileges."""
        print("Admin Privileges:")
        for p in self.privileges:
            print(f"- {p}")


class Admin(Person):
    """Library system administrator"""

    def __init__(self, first_name, last_name, email):
        super().__init__(first_name, last_name, email)
        self.privileges = Privileges()
