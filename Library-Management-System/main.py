import json

books = {}

try:
    with open("books.txt", "r") as file:
        books = json.load(file)
except FileNotFoundError:
    books = {}

def save_data():
    with open("books.txt", "w") as file:
        json.dump(books, file, indent=4)
while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Issue Book")
    print("7. Return Book")
    print("8. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        books[book_id] = {
            "Title": title,
            "Author": author,
            "Status": "Available"
        }

        save_data()
        print("✅ Book Added Successfully!")
    elif choice == "2":
        if not books:
            print("No books available.")
        else:
            print("\n===== Book List =====")
            for book_id, details in books.items():
                print(f"Book ID : {book_id}")
                print(f"Title   : {details['Title']}")
                print(f"Author  : {details['Author']}")
                print(f"Status  : {details['Status']}")
                print("---------------------------")
    elif choice == "3":
        book_id = input("Enter Book ID to Search: ")

        if book_id in books:
            print("\n✅ Book Found")
            print(f"Book ID : {book_id}")
            print(f"Title   : {books[book_id]['Title']}")
            print(f"Author  : {books[book_id]['Author']}")
            print(f"Status  : {books[book_id]['Status']}")
        else:
            print("❌ Book Not Found!")
    elif choice == "4":
        book_id = input("Enter Book ID to Update: ")

        if book_id in books:
            title = input("Enter New Book Title: ")
            author = input("Enter New Author Name: ")

            books[book_id]["Title"] = title
            books[book_id]["Author"] = author

            save_data()
            print("✅ Book Updated Successfully!")
        else:
            print("❌ Book Not Found!")
    elif choice == "5":
        book_id = input("Enter Book ID to Delete: ")

        if book_id in books:
            del books[book_id]
            save_data()
            print("✅ Book Deleted Successfully!")
        else:
            print("❌ Book Not Found!")
    elif choice == "6":
        book_id = input("Enter Book ID to Issue: ")

        if book_id in books:
            if books[book_id]["Status"] == "Available":
                books[book_id]["Status"] = "Issued"
                save_data()
                print("✅ Book Issued Successfully!")
            else:
                print("❌ Book is Already Issued!")
        else:
            print("❌ Book Not Found!")
    elif choice == "7":
        book_id = input("Enter Book ID to Return: ")

        if book_id in books:
            if books[book_id]["Status"] == "Issued":
                books[book_id]["Status"] = "Available"
                save_data()
                print("✅ Book Returned Successfully!")
            else:
                print("❌ Book is Already Available!")
        else:
            print("❌ Book Not Found!")
    elif choice == "8":
        print("🙏 Thank You for Using Library Management System!")
        break

    else:
        print("❌ Invalid Choice! Please try again.")