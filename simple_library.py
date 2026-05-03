class Book:
    def __init__(self, id, name, quantity):
        self.id = id
        self.name = name
        self.quantity = quantity

class User:
    def __init__(self, id, name, password):
        self.id = id
        self.name = name
        self.password = password
        self.borrowBooks = [ ]

class Library:
    def __init__(self,name):
        self.name = name
        self.users = []
        self.books = []
        self.borrowList = []
        self.returnList = []

    def addBook(self,id, name, quantity):
        book = Book(id, name, quantity)
        self.books.append(book)
        

    def addUser(self,id, name, password):
        user = User(id, name, password)
        self.users.append(user)

    def borrowBook(self, id):
        
        if id in [book.id for book in current_user.borrowBooks]:
            print(f"The book with ID {id} has already been borrowed.")
        else:
            flage = False
            for book in self.books:
                if book.id == id:
                    if book.quantity>0:
                        current_user.borrowBooks.append(book)
                        book.quantity -= 1
                        borrow={
                            "user_id":current_user.id,
                            "user_name":current_user.name,
                            "book_id":book.id,
                            "book_name":book.name
                        }
                        
                        self.borrowList.append(borrow)
                        print(f"{book.name} borrow successfully !")
                        flage = True
                        return
                    else:
                        print("Book stock Out.")
                        return
            if flage == False:
                print(f"There is no book with ID {id}")
            
    def return_book(self,id):
        
        for book in current_user.borrowBooks:
            if book.id == id:
                book.quantity +=1
                ret_book={
                    "book_id":id,
                    "book_name":book.name,
                    "user_id":current_user.id,
                    "user_name":current_user.name
                }
                self.returnList.append(ret_book)
                current_user.borrowBooks.remove(book)
                return
        print(f"No Book found for ID {id} ")


def printBooks(books):
    print()
    for book in books:
        print(f"{book.id}\t{book.name}\t\t{book.quantity}")
    

my_library = Library("Bati Ghor")
my_library.addBook(11,"Python",5)
my_library.addUser(1,"admin", "admin")
my_library.addUser(2,"Ekthiar", "")


current_user = None


while True:
    if current_user == None:
        #show login registration
        option = input("\n\nLogin(L) | Registration(R)\n:- ")
        if option == "L" or option == "l":
            
            while True:
                try:
                    id = int(input("\nEnter id: "))
                    break
                except ValueError:
                    print("Id will be Integer.")

            password = input("Enter password: ")

            metch = False
            for user in my_library.users:
                if user.id == id and user.password == password:
                    current_user = user
                    metch = True
                    break
            if metch == False:
                print("\n No user found.")
            
        elif option == "R" or option == 'r':
            
            id = int(input("Enter id:"))
            name = input("Enter name:")
            password = input("Enter password:")
            my_library.addUser(id, name, password)
            user = User(id, name, password)
            print("User add successfully !")
            current_user = user
            
        else:
            print("\nselect valid option!")

    else:
        if current_user.name == "admin":
            print(f"\nWelcome back, {current_user.name}!\n")
            print("1. Show All Book")
            print("2. Show All User")
            print("3. Borrow Record")
            print("4. Return Record")
            print("5. Add Book")
            print("6. Add User")
            print("7. Sign out")
            opt = int(input("Chose option: "))
    
            if opt == 1:
                printBooks(my_library.books)
            
            elif opt == 2:
                flage = 0
                for user in my_library.users:
                    print(f"{user.id} - {user.name} - \"{user.password}\" ")
                    flage = 1
                    
                if flage==0:
                    print("No user resister")
            
            elif opt == 3:
                flage = 0
                for item in my_library.borrowList:
                    print(f"{item["book_id"]}-{item["book_name"]}, {item["user_id"]}-{item["user_name"]}")
                    flage = 1
                    
                if flage==0:
                    print("Empty Record")
                    
            elif opt == 4:
                flage = 0
                for item in my_library.returnList:
                    print(f"{item["book_id"]}-{item["book_name"]}, {item["user_id"]}-{item["user_name"]}")
                    flage = 1
                    
                if flage==0:
                    print("Empty Record")
            
            elif opt == 5:
                while True:
                    try:
                        id = int(input("\nEnter id: "))
                        break
                    except ValueError:
                        print("Id will be Integer.")

                name = input("Enter name: ")
            
                while True:
                    try:
                        quantity = int(input("Enter quantity: "))
                        break
                    except ValueError:
                        print("quantity will be Integer.")
                    
                book =my_library.addBook(id,name,quantity)
                print(f"{name} book added successfully !")
                
            elif opt == 6:
                while True:
                    try:
                        id = int(input("\nEnter id: "))
                        break
                    except ValueError:
                        print("Id will be Integer.")

                name = input("Enter name: ")
                password = input("Enter password: ")

                user =my_library.addUser(id,name,password)
                print(f"{id} - {name} user added successfully !")
                
            
            elif opt == 7:
                current_user = None
        else:
            print(f"\nWelcome back, {current_user.name}!\n")
            print("1. Show All Book")
            print("2. Borrow Book")
            print("3. Return Book")
            print("4. Sign out")
            opt = int(input("Chose option: "))
            
            if opt == 1:
                printBooks(my_library.books)
            
            elif opt == 2:
                while True:
                    try:
                        id = int(input("\nEnter id: "))
                        break
                    except ValueError:
                        print("Id will be Integer.")
                my_library.borrowBook(id)
            
            elif opt == 3:
                if len(current_user.borrowBooks) !=0:
                    for book in current_user.borrowBooks:
                        print(f"{book.id}\t{book.name}")
                        print()
                    while True:
                        try:
                            id = int(input("\nEnter id: "))
                            break
                        except ValueError:
                            print("Id will be Integer.")
                            
                    my_library.return_book(id)
                else:
                    print("You have no book to return..")

            elif opt == 4:
                current_user = None

            
        

