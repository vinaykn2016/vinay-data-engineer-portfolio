from models import LibraryItem, Book, Magazine, DVD, Member


def main():

    print("===== LIBRARY MANAGEMENT SYSTEM =====")

    # Create library items
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Tech Monthly", 2, 45)
    dvd = DVD("Python Tutorial", 3, 120)

    items = [book, magazine, dvd]

    # Create members
    alice = Member("Alice", 101, max_items=2)
    bob = Member("Bob", 102, max_items=1)

    # 1. Successful borrowing
    print("\n--- Borrowing Items ---")

    try:
        alice.borrow(book)
        print("Alice borrowed:", book.title)

        alice.borrow(magazine)
        print("Alice borrowed:", magazine.title)

    except ValueError as e:
        print("Could not borrow:", e)

    print("Alice's borrowed items:", alice.borrowed_titles())

    # 2. Already borrowed error
    print("\n--- Already Borrowed Test ---")

    try:
        bob.borrow(book)
    except ValueError as e:
        print("Could not borrow:", e)

    # 3. Borrowing limit error
    print("\n--- Borrowing Limit Test ---")

    try:
        alice.borrow(dvd)
    except ValueError as e:
        print("Could not borrow:", e)

    # 4. Invalid return
    print("\n--- Invalid Return Test ---")

    try:
        bob.return_item(book, 3)
    except ValueError as e:
        print("Could not return:", e)

    # 5. Successful return
    print("\n--- Successful Return ---")

    try:
        fee = alice.return_item(book, 3)

        print("Alice returned:", book.title)
        print("Late fee: Rs", fee)

    except ValueError as e:
        print("Could not return:", e)

    print("Alice's borrowed items:", alice.borrowed_titles())
    print("Book available:", book.is_available())

    # 6. Polymorphism
    print("\n--- Polymorphism: Late Fees ---")

    for item in items:
        print(
            item.describe(),
            "-> Late fee for 3 days: Rs",
            item.late_fee(3)
        )

    # 7. Encapsulation
    print("\n--- Encapsulation Test ---")

    try:
        print(book.__available)
    except AttributeError as e:
        print("Cannot access private attribute:", e)

    print("Availability using method:", book.is_available())

    # 8. Class attribute
    print("\n--- Class Attribute ---")

    print("Total items created:", LibraryItem.total_items)

    print("\n===== DEMO COMPLETED =====")


if __name__ == "__main__":
    main()