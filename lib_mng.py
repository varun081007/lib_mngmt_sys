import json
import os

class Book:
    def __init__(self, book_id, title, author, is_issued=False, issued_to=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = is_issued
        self.issued_to = issued_to

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_issued": self.is_issued,
            "issued_to": self.issued_to
        }

class User:
    def __init__(self, username, password, issued_books=None):
        self.username = username
        self.password = password
        self.issued_books = issued_books if issued_books else []

    def to_dict(self):
        return {
            "username": self.username,
            "password": self.password,
            "issued_books": self.issued_books
        }

class LibrarySystem:
    def __init__(self):
        self.books_file = "books.json"
        self.users_file = "users.json"
        self.books = self.load_books()
        self.users = self.load_users()

    def load_books(self):
        if not os.path.exists(self.books_file):
            return {}
        with open(self.books_file, "r") as f:
            data = json.load(f)
            return {bid: Book(**info) for bid, info in data.items()}

    def save_books(self):
        with open(self.books_file, "w") as f:
            json.dump({bid: b.to_dict() for bid, b in self.books.items()}, f, indent=4)

    def load_users(self):
        if not os.path.exists(self.users_file):
            return {}
        with open(self.users_file, "r") as f:
            data = json.load(f)
            return {username: User(**info) for username, info in data.items()}

    def save_users(self):
        with open(self.users_file, "w") as f:
            json.dump({u: user.to_dict() for u, user in self.users.items()}, f, indent=4)

    def register_user(self, username, password):
        if username in self.users:
            print("Username already exists.")
            return
        self.users[username] = User(username, password)
        self.save_users()
        print("Registration successful!")

    def login(self, username, password):
        if username in self.users and self.users[username].password == password:
            return self.users[username]
        return None

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            print("Book ID already exists!")
            return
        self.books[book_id] = Book(book_id, title, author)
        self.save_books()
        print("Book added successfully!")

    def search_book(self, keyword):
        keyword = keyword.lower()
        found = [b for b in self.books.values()
                 if keyword in b.book_id.lower() or keyword in b.title.lower()]

        if not found:
            print("No books found.")
            return

        for book in found:
            status = f"Issued to {book.issued_to}" if book.is_issued else "Available"
            print(f"[{book.book_id}] {book.title} by {book.author} - {status}")

    def issue_book(self, username, book_id):
        if book_id not in self.books:
            print("Invalid Book ID.")
            return

        book = self.books[book_id]
        user = self.users[username]

        if book.is_issued:
            print("Book already issued!")
            return

        book.is_issued = True
        book.issued_to = username
        user.issued_books.append(book_id)

        self.save_books()
        self.save_users()
        print("Book issued successfully.")

    def return_book(self, username, book_id):
        user = self.users[username]

        if book_id not in user.issued_books:
            print("You have not issued this book.")
            return

        book = self.books[book_id]
        book.is_issued = False
        book.issued_to = None
        user.issued_books.remove(book_id)

        self.save_books()
        self.save_users()
        print("Book returned successfully.")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return
        for book in self.books.values():
            status = f"Issued to {book.issued_to}" if book.is_issued else "Available"
            print(f"[{book.book_id}] {book.title} by {book.author} - {status}")

def main():
    system = LibrarySystem()

    while True:
        print("\n==== Library Management System ====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            system.register_user(username, password)

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            user = system.login(username, password)

            if user:
                print(f"\nWelcome, {username}!")
                while True:
                    print("\n---- User Menu ----")
                    print("1. Search Book")
                    print("2. Issue Book")
                    print("3. Return Book")
                    print("4. View All Books")
                    print("5. Logout")
                    c = input("Enter choice: ")

                    if c == "1":
                        keyword = input("Enter book title/ID to search: ")
                        system.search_book(keyword)

                    elif c == "2":
                        book_id = input("Enter book ID to issue: ")
                        system.issue_book(username, book_id)

                    elif c == "3":
                        book_id = input("Enter book ID to return: ")
                        system.return_book(username, book_id)

                    elif c == "4":
                        system.display_books()

                    elif c == "5":
                        break
                    else:
                        print("Invalid choice.")

            else:
                print("Invalid username or password.")

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
