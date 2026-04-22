# #~ LIBRARY.PY
# #project 
# #~ADD BOOKS
# books = []
# issued_books = []

# def Add_Books():
#     name=input("Enter book name: ")
#     books.append(name)
#     print("Book added ")
# def show_books():
#     if len(books)==0:
#         print("No books in the library.")
#     else:
#         print("Books in the library:")
#         for book in books:
#             print(book)

# def issue_books():
#     name=input("enter the book name ")
#     if name in books:
#         books.remove(name)
#         issued_books.append(name)
#         print("book issued")
#     else:
#         print("book not available")

# def return_books():
#     name=input("enter the book name ")
#     if name in issued_books:
#         issued_books.remove(name)
#         books.append(name)
#         print("book returned")
#     else:
#         print("book not issued ")

    




# # ! Main body

# def library():
#     while True:
#         print("\n 1.Add Books")
#         print("2.Show Books")
#         print("3.Issue Books")
#         print("4.Return Books")
#         print("5.Exit")

#         choice  =int(input("Enter your choice: "))
#         if  choice ==1:
#             Add_Books()
#         elif choice==2:
#             show_books()
#         elif choice==3:
#             issue_books()
#         elif choice==4:
#             return_books()
#         elif choice==5:
#             # exit_books()
#             print("Exiting the program...")
#             break
#         else:
#             print("invalid choice , try again ")
# library()




#~ LIBRARY.PY
books=[]
issued_books=[]
def add_books():
    name=input("enter book name:")
    books.append(name)
    print("books added")
def  show_books():
    print("books in the library:")
    for book in books:
        print(book)
def issue_books():
    name =input("enter books name:")
    if name in books:
        books.remove(name)
        issued_books.append(name)
        print("books issued")
    else:
        print("books not available")
def return_books():
    name = input("enter book name:")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print("books returned")
    else:
        print("books not issued")



def library():
    while True:
        print("1.add books")
        print("2.show books")
        print("3.issue books")
        print("4.return books")
        print("5.exit")
        choice =int (input("enter your choice: "))
        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice == 5:
            print("thank you")
            break
        else:
            print("invalid choice, try again")
library()


