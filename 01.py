# expense tracker 
expenselist=[]#list of expense of dictionary 
print("Welcome to expense Tracker App")
while True :
    print("=====>Menu<======")
    print("1. ➕ Add expense")
    print("2. 👁️  View all expense")
    print("3.The total spending")
    print("4. 🏃 Exit out of App")
    choice = int(input("Please enter your choice: "))
    # 1.Add expense
    if choice == 1:
        date = int(input("On which day you have spend: "))
        category = input("which type of spend like food 😋 or shopping 👜: ")
        description = input("description about what do u spend: ")
        amount = float(input("Enter the amount: "))
        expense_item = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenselist.append(expense_item)
        print("\nDone! expense has been added successfully")
    #2.view all expense
    elif choice == 2:
        if len(expenselist) == 0:
            print("There is no expenses added please add the expenses first")
        else:
            print("These are the expenses you have done!")
            count = 1
            for eachspend in expenselist:
                print(f"spend number {count} -->\n"
                    f"Date : {eachspend['date']}\n"
                    f"Category    : {eachspend['category']}\n"
                    f"Description : {eachspend['description']}\n"
                    f"Amount      : {eachspend['amount']}\n")
                count += 1
    #3.The total spending
    elif choice == 3:
        total = 0
        for eachspend in expenselist:
            total += eachspend["amount"]
        print("\nTotal expense: ", total)
    #4. Exit
    elif choice == 4:
        print("Thank you for using the app")
        break
    else:
        print("Invalid choice, please try again.")


       