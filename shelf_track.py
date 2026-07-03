""" ShelfTrack Bookstore Inventory Management System:4
This modules provides a command-line interface for bookstore clerks
 to manage a relational database of books and authors.
 It supports adding, updating, deleting, searching,
 and viewing comprehensive inventory details.
"""

import sqlite3


def initialize_db():
    """ Initializes the bookstore database by creating the author
    and book tables if they do not already exist,
      and populates them with default starter data
    """
    with sqlite3.connect('ebookstore.db') as db:
        cursor = db.cursor()
# creating author table first
        cursor.execute(''' CREATE TABLE IF NOT EXISTS author (
                       id INTEGER PRIMARY KEY, name TEXT, country TEXT )''')
# creating book table
        cursor.execute('''CREATE TABLE IF NOT EXISTS book (
                      id INTEGER PRIMARY KEY, title TEXT, authorID INTEGER,
                       qty INTEGER,
                       FOREIGN KEY (authorID) REFERENCES author(id))''')


# populate authors table first
    authors_info = [
        (1290, 'Charles Dickens', 'England'),
        (8937, 'J.K Rowling', 'England'),
        (2356, 'C.S Lewis', 'Ireland'),
        (6380, 'J.R.R Tolkien', 'South Africa'),
        (5620, 'Lewis Carrooll', 'England'),
        ]

    with sqlite3.connect('ebookstore.db') as db:
        cursor = db.cursor()
        # use executemany for multiple tuples at once
        cursor.executemany(''' INSERT OR IGNORE INTO author (id, name, country)
                        VALUES(?, ?, ?)''', authors_info)


# populate book table second
    books_data = [
        (3001, 'A Tale of Two Cities', 1290, 30),
        (3002, "Harry Potter and the Philosopher's stone", 8937, 40),
        (3003, 'The Lion, the witch and the wardrobe', 2356, 25),
        (3004, 'The Lord of the Rings', 6380, 37),
        (3005, "Alice's Adventures in Wonderland", 5620, 12),
        ]

    with sqlite3.connect('ebookstore.db') as db:
        cursor = db.cursor()
        cursor.executemany(''' INSERT OR IGNORE INTO book (id, title,
                            authorID,
                            qty) VALUES (?, ?, ?, ?)''', books_data)
        db.commit()


def enter_book():
    """ Adds a new book to the database. Validates that IDs are 4-digit
      numeric values, and checks if the author exists. If author is new,
        prompts for their details.
    """
    try:
        bid = input("Enter 4-digit book ID: ")
        if len(bid) != 4 or not bid.isdigit():
            print("Error: ID must be 4 digits. ")
            return

        title = input("Enter book title: ")
        aid = input(" Enter author id: ")

        # 4 digit integer validation for author ID.
        if len(aid) != 4 or not aid.isdigit():
            print("Error: Author ID must be exactly 4 digits. ")
            return
        qty = int(input("Enter quantity: "))

        with sqlite3.connect('ebookstore.db') as db:
            cursor = db.cursor()

# Check if author exists to prevent an inner join issue
# and ensure program doesn't crash.
            cursor.execute("Select id FROM author WHERE id = ?", (aid,))
            if not cursor.fetchone():
                print(f"\nAuthor ID {aid} not found in the database.")
                print("Please provide author details to sync tables securely:")
                auth_name = input("Enter author name: ")
                auth_country = input("Enter author country: ")
                cursor.execute(
                    " INSERT INTO author(id, name, country) VALUES (?, ?, ?)",
                    (aid, auth_name, auth_country)
                )
            cursor.execute(
                "INSERT INTO book (id, title, authorID, qty)"
                "VALUES (?, ?, ?, ?)",
                (bid, title, aid, qty)
            )
            db.commit()
            print("Book added succesfully! ")

    except ValueError:
        print("Error: quantity must be a number. ")
    except sqlite3.IntegrityError:
        print("Error: book ID already exists. ")


def update_book():
    """
    Updates an existing book's record.
    Displays current associated author metadata and lets the user modify the
    quantity, title, or author information dynamically.
    """
    bid = input("Enter the ID of the book you're updating: ")

    with sqlite3.connect('ebookstore.db') as db:
        cursor = db.cursor()

        cursor.execute('''SELECT book.title, author.name, author.country,
                       book.qty, book.authorID FROM book
                       INNER JOIN author ON book.authorID = author.id
                       WHERE book.id = ?''', (bid,))

        result = cursor.fetchone()

        if not result:
            print("Sorry, book not found.")
            return

        title, auth_name, auth_country, qty, auth_id = result
        print(
            f"\nCurrent details: Title:{title},"
            f"Author:{auth_name},({auth_country}), ({auth_id}) Qty:{qty}"
        )

        print("\nWhat would you like to update:")
        print("1. Quantity (Default)")
        print("2. Title")
        print("3. Author ID")
        choice = input("Enter choice, leave blank for qty").strip() or "1"

        try:

            if choice == "2":
                new_title = input("Enter new title: ")
                cursor.execute(
                    "UPDATE book SET title = ? WHERE id = ? ",
                    (new_title, bid)
                )

            elif choice == "3":
                new_name = input("Enter new author name: ")
                new_country = input("Enter new author country: ")
                cursor.execute(
                    "UPDATE author SET name = ?, country = ? WHERE id = ?",
                    (new_name, new_country, auth_id)
                )

            else:
                # default option to update qty
                new_qty = int(input("Enter new quantity: "))
                cursor.execute(
                    "UPDATE book SET qty = ? WHERE id = ?",
                    (new_qty, bid)
                )

            db.commit()
            print("Update finished!")

        except ValueError:
            print("Error: please enter a valid numeric value. ")


def delete_book():
    """
    Deletes a book record from the database using its unique book ID
    """
    bid = input("Enter Book ID to delete: ")
    with sqlite3.connect('ebookstore.db') as db:
        cursor = db.cursor()
        cursor.execute("DELETE FROM book WHERE id = ?", (bid,))
        db.commit()
        print("Book deleted.")


def search_books():
    """
    Searches for books by matching against a specific ID or title pattern.
    """
    search = input("Enter Book ID or Title to search: ")
    with sqlite3.connect('ebookstore.db') as db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM book WHERE id = ? OR title LIKE ?",
                       (search, f"%{search}%"))
        results = cursor.fetchall()
        for r in results:
            print(r)


def view_all():
    """
    Displays all stored books using an INNER JOIN accross relational tables,
    formatting records visually with labeled zip mappings.
    """
    with sqlite3.connect('ebookstore.db') as db:
        cursor = db.cursor()
        cursor.execute('''SELECT book.title, author.name, author.country
                          FROM book
                          INNER JOIN author ON book.authorID = author.id''')
        rows = cursor.fetchall()
        labels = ["Title", "Author's Name", "Author's Country"]
        for row in rows:
            print("\n" + "-"*20)
            # Use zip() to pair labels with database values
            for label, value in zip(labels, row):
                print(f"{label}: {value}")


# Main loop.
def main():
    """
    Executes the core runtime loop,
    routing user selection choices to their respective inventory operations
    safely.
    """

    initialize_db()
    while True:
        # User menu
        print("\n--- BOOKSTORE INVENTORY MENU ---")
        print("1. Enter book")
        print("2. Update book")
        print("3. Delete book")
        print("4. Search books")
        print("5. View details of all books")
        print("0. Exit")

        choice = input("\nSelect an option: ")

        if choice == '1':
            enter_book()
        elif choice == '2':
            update_book()
        elif choice == '3':
            delete_book()
        elif choice == '4':
            search_books()
        elif choice == '5':
            view_all()
        elif choice == '0':
            print("Goodbye!")
            break  # Properly close program
        else:
            print("Invalid input, try again.")


if __name__ == "__main__":
    main()
