books=[]

while True:
    print("\n================library Management system===========")
    print("1.ADD BOOK")
    print("2.VIEW BOOK")
    print("3.SEARCH BOOK")
    print("4.RETURN BOOK")
    print("5.EXIST")
    
    choice=input("Enter your choice....")
    
    if choice=="1":
        name=input("Enter book name:")
        books.append({"name:",name,"status""Available"})
        print("book add successfully!")
        
    elif choice=="2":
        if not books:
            print("no book are available")
        for book in books:
            print(book["name"],"-",book["status"])
            
    elif choice == "3":
        name = input("Enter book name: ")
        found = False
        for book in books:
            if book["name"].lower() == name.lower():
                print("Book:", book["name"], "-", book["status"])
                found = True
        if not found:
            print("Book not found!")
            
    elif choice =="4":
        name=input("Enter book name to issue:")
        for book in books:
            if book["name"].lower() == name.lower():
                if book["status"] == "Issued":
                    book["status"] = "Available"
                    print("Book returned successfully!")
                else:
                    print("Book is already available.")
                break
        else:
            print("Book not found!")

    elif choice == "6":
        print("Thank you for using the Library System!")
        break

    else:
        print("Invalid choice!")
