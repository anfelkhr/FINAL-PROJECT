import json
import random

# === Load/Save Functions ===
def load_admins():
    with open("admins.json", "r") as f:
        return json.load(f)

def save_admins(data):
    with open("admins.json", "w") as f:
        json.dump(data, f, indent=4)

def load_students():
    with open("students.json", "r") as f:
        return json.load(f)

def save_students(data):
    with open("students.json", "w") as f:
        json.dump(data, f, indent=4)

def load_books():
    with open("books.json", "r") as f:
        return json.load(f)

def save_books(data):
    with open("books.json", "w") as f:
        json.dump(data, f, indent=4)

def load_authors():
    with open("authors.json", "r") as f:
        return json.load(f)

def save_authors(data):
    with open("authors.json", "w") as f:
        json.dump(data, f, indent=4)

# === Classes ===
class Admin:
    def __init__(self, id, name, password, email):
        self.id = id
        self.name = name
        self.password = password
        self.email = email

class Author:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.books = []

class Book:
    def __init__(self, id, name,desc, booknbr, rembks):
        self.id = id
        self.name = name
        self.desc = desc
        self.booknbr = booknbr
        self.rembks = rembks
        self.writers = []


class Student:
    def __init__(self, id, name, password):
        self.id = id
        self.name = name
        self.password = password
        self.books = {}

# === Admin Menu ===
def admin_menu(admin):
    while True:
        print("\nAdmin Menu")
        print("1. Add Book")
        print("2. Update Book Information")
        print("3. Delete Book")
        print("4. Add Author")
        print("5. Assign Author to a Book")
        print("6. Delete Author")
        print("7. Update Author Info")
        print("8. Logout")
        choice = input("Enter choice: ")

        #add book
        if choice == "1":
            books = load_books()
            book_id = "BK" + str(random.randint(10000000000000, 99999999999999))
            name = input("Enter book name: ")
            desc = input("Enter description: ")
            booknbr = int(input("Enter total number of copies: "))
            rembks = booknbr 
            writers = []
            book = {
               "id": book_id,
               "name": name,
               "desc": desc,
               "booknbr": booknbr,
               "rembks": rembks,
               "writers": writers
            }
            books.append(book)
            print("Book added successfully!")
            save_books(books)
         #update book
        elif choice == "2":
            books = load_books()
            book_id = input("Enter book ID: ").strip()
            found = False

            for b in books:
                if b["id"] == book_id:
                    found = True
                    print("\nWhat do you want to update?")
                    print("1. Name")
                    print("2. Description")
                    print("3. Number of books")
                    update_choice = input("Enter choice: ")
                    if update_choice == "1":
                        b["name"] = input("New name: ")
                    elif update_choice == "2":
                        b["desc"] = input("New description: ")
                    elif update_choice == "3":
                        b["booknbr"] = int(input("New number of books: "))
                        b["rembks"] = b["booknbr"]
                    else:
                        print("Invalid choice.")
                        break
                    
                    save_books(books)
                    print("Book updated.")
                    break
            if not found:
                print("Book not found.")
        #delete book
        elif choice == "3":
            books = load_books()
            students = load_students()
            book_id = input("Enter book ID: ").strip()
            
            book_exists = False
            for b in books:
                if b["id"] == book_id:
                    book_exists = True
                    break
            if not book_exists:
                print("Book not found.")
                continue
            
            was_borrowed = False
            for s in students:
                if book_id in s["books"]:
                    was_borrowed = True
                    break
            if was_borrowed:
                 print("Cannot delete. Book was already borrowed.")
                
            else:
                for i,b in enumerate(books):
                    if b["id"] == book_id:
                        del books[i]
                        save_books(books)
                        print("Book deleted.")
                        break

        #add author
        elif choice == "4":
            authors = load_authors()
            name = input("Author name: ")
            author_id = "AU" + str(random.randint(10000000000000, 99999999999999))
            author = {
                "id": author_id,
                "name": name,
                "books": []
            }
            authors.append(author)
            save_authors(authors)
            print("Author added.")

        # assign author to book
        elif choice == "5":
            books = load_books()
            authors = load_authors()
            book_id = input("Book ID: ").strip()

            #check if book exists
            book_found = False
            for b in books:
                if b["id"] == book_id:
                    book_found = True
                    break
            if not book_found:
                print("Book not found.")
                continue

            author_name = input("Author name: ").strip()
            author_found = False
            for a in authors:
                if a["name"].lower()== author_name.lower():
                    author_found = True
                    break
            if not author_found:
                print("Author not available.")
                continue
            
            for b in books:
                if b["id"] == book_id:
                    if author_name not in b["writers"]:
                        b["writers"].append(author_name)
                        print("Author assigned to book.")
                        save_books(books)
                    else:
                        print("Author already assigned to this book.")
                    break
            for a in authors:
                if a["name"].lower() == author_name.lower():
                    if book_id not in a["books"]:
                        a["books"].append(book_id)
                        save_authors(authors)
                        print("Book added to author's books.")
                    else:
                        print("Book already exists in author's books.")
                        break
        

        #delete author
        elif choice == "6":
            authors = load_authors()
            author_id = input("Author ID to delete: ").strip()
            for i,a in enumerate(authors):
                if a["id"]== author_id:
                    del authors[i]
                    save_authors(authors)
                    print("Author deleted.")
                    break
            else:
                print("Author not found.")

        #update author info
        elif choice == "7":
            authors = load_authors()
            author_id = input("Enter author ID: ").strip()
            for a in authors:
                if a["id"] == author_id:
                    a["name"] = input("New name: ")
                    save_authors(authors)
                    print("Author updated.")
                    break
            else:
                print("Author not found.")

        elif choice == "8":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

# === Student Menu ===
def student_menu(student):
    while True:
        print(f"\nWelcome, {student.name}")
        print("1. Search for books")
        print("2. Search for authors")
        print("3. Loan a book")
        print("4. Return a book")
        print("5. Logout")

        choice = input("Enter choice: ")

        #search for books
        if choice == "1":
            books = load_books()
            bookname = input("Enter book name: ").lower().strip()
            found = False
            for b in books:
                if bookname in b["name"].lower():
                    print(f"{b['id']} - {b['name']} ")
                    print(f"Description: {b['desc']}")
                    print(f"Available copies: {b['rembks']}")
                    found = True
            if not found:
                print("Book not found.")
            

        #search for authors
        elif choice == "2":
            authors = load_authors()
            authorname = input("Enter author name: ").lower().strip()
            found = False
            for a in authors:
                if authorname in a["name"].lower():
                    print(f"{a['id']} - {a['name']}")
                    found = True
            if not found:
                print("Author not found.")    

        #loan a book
        elif choice == "3":
            students = load_students()
            for s in students:
                if s["id"] == student.id:
                    student.books = s["books"]
            
            if len(student.books) >= 3:
                 print("You have already borrowed 3 books. Return one before borrowing more.")
                 continue
            
            books = load_books()
            book_id = input("Enter book ID to borrow: ").strip()
            for b in books:
                if b["id"] == book_id:
                    if b["rembks"] > 0:
                        if book_id in student.books:
                            print("You have already borrowed this book.")
                            break
                        student.books[book_id] = b["name"]
                        b["rembks"] -= 1
                        save_books(books)
                    
                    #to update student books in the file
                        students = load_students()
                        for s in students:
                            if s["id"] == student.id:
                                s["books"] = student.books
                        save_students(students)
                        print("Book loaned.")
                    else:
                         print("Book is out of stock.")
                    break
            else:
                 print("Book not found.")

        #return a book
        elif choice == "4":
            if not student.books:
                print("You haven't borrowed any books.")
            else:
                print("Borrowed books:")
                for bid, bname in student.books.items():
                    print(f"{bid} - {bname}")
                book_id = input("Book ID to return: ").strip()
                if book_id in student.books:
                    del student.books[book_id]
                    books = load_books()
                    for b in books:
                        if b["id"] == book_id:
                            b["rembks"] += 1
                    save_books(books)

                    students = load_students()
                    for s in students:
                        if s["id"] == student.id:
                            s["books"] = student.books
                    save_students(students)
                    print("Book returned.")
                else:
                    print("Invalid ID.")

        elif choice == "5":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")


# === Main Program ===
def main():
    print("--- LIBRARY MANAGEMENT SYSTEM ---")
    while True:
        print("\n1. Login as Admin")
        print("2. Login as Student")
        print("3. Exit")
        option = input("Enter your choice: ")

        if option == "1":
            admins = load_admins()
            admin_id = input("Admin ID: ")
            pwd = input("Password: ")
            admin = None
            for a in admins:
                if a["id"] == admin_id and a["password"] == pwd:
                    admin = Admin(a["id"], a["name"], a["password"], a["email"])
                    break

            if admin:
                admin_menu(admin)
            else:
                print("Invalid admin credentials.")

        elif option == "2":
            students = load_students()
            student_id = input("Student ID: ")
            pwd = input("Password: ")
            student = None
            for s in students:
                if s["id"] == student_id and s["password"] == pwd:
                    student = Student(s["id"], s["name"], s["password"])
                    break

            if student:
                student_menu(student)
            else:
                print("Invalid student credentials.")

        elif option == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

main()

