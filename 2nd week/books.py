
books = []

while True:

    command = input("\nEnter ADD, REMOVE, SEARCH or EXIT: ")

   
    if command == "ADD":
        title = input("Enter book title: ")
        author = input("Enter author: ")

        book = {"title": title, "author": author}

        if book in books:
            print("Book already exists")
        else:
            books.append(book)
            print("Book added successfully")

    
    elif command == "REMOVE":
        title = input("Enter book title to remove: ")

        found = False

        for book in books:
            if book["title"] == title:
                books.remove(book)
                found = True
                print("Book removed successfully")
                break

        if found == False:
            print("Book not found")

    elif command == "SEARCH":
        title = input("Enter book title to search: ")

        found = False

        for book in books:
            if book["title"] == title:
                print(f"Book found: {book['title']} by {book['author']}")
                found = True
                break

        if found == False:
            print("Book not found")

    elif command == "EXIT":
        print("Goodbye!")
        break

    else:
        print("Invalid input")
