books = []
borrowed_books = []


def display_menu():
    print("\n===== LIBRARY SYSTEM MENU =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

def add_book():
    title = input("Enter book title: ").strip()
    
    if title == "":
        print("Invalid input! Title cannot be empty.")
        return
    
    books.append(title)
    print(f"Book '{title}' added successfully!")

def view_books():
    if not books:
        print("No books available.")
        return
    
    print("\nAvailable Books:")
    for i, book in enumerate(books, 1):
        print(f"{i}. {book}")

def borrow_book():
    if not books:
        print("No books available to borrow.")
        return
    
    view_books()
    
    try:
        choice = int(input("Enter book number to borrow: "))
        
        if choice < 1 or choice > len(books):
            print("Invalid choice!")
            return
        
        book = books.pop(choice - 1)
        borrowed_books.append(book)
        print(f"You borrowed '{book}'")
    
    except ValueError:
        print("Invalid input! Please enter a number.")

def return_book():
    if not borrowed_books:
        print("No borrowed books to return.")
        return
    
    print("\nBorrowed Books:")
    for i, book in enumerate(borrowed_books, 1):
        print(f"{i}. {book}")
    
    try:
        choice = int(input("Enter book number to return: "))
        
        if choice < 1 or choice > len(borrowed_books):
            print("Invalid choice!")
            return
        
        book = borrowed_books.pop(choice - 1)
        books.append(book)
        print(f"You returned '{book}'")
    
    except ValueError:
        print("Invalid input! Please enter a number.")


def main():
    while True:
        display_menu()
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            borrow_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please enter 1-5 only.")

main()