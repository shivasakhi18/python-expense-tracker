from datetime import date,datetime


def add_expense():
    today = date.today()
    category = input("Enter category: ").strip().title()
    if category.strip() == "":
        print("Category cannot be empty")
        return
    amount = input("Enter amount: ")
    try:
        amount = int(amount)
        if amount<=0:
            print("Amount must be positive")
            return
    except ValueError:
        print("Please enter a valid number")
        return

    with open("expenses.txt","a") as file:
        file.write(category + "," + str(amount) +","+ str(today) + "\n")
    

    print("Expense saved")
def view_expense():
    count = 1
    with open("expenses.txt","r") as file:
        for line in file:
            if line.strip() == "":
                continue
            data=line.strip().split(",")
            category = data[0].strip().title()
            amount = data[1]
            if len(data) == 3:
                expense_date = data[2]
                print(count,".",category, "|", amount, "|", expense_date)
            else:
                print(count,".",category, "|", amount)
            count += 1

def delete_expense():
    expenses = load_expenses()
    if not expenses:
        print("No expenses available")
        return
    count = 1

    for line in expenses:
        print(count,".", line.strip())
        count += 1
    try:
        choice = int(input("Enter the expense number to delete: "))
    except ValueError:
        print("Please enter a valid number")
        return
    if choice < 1 or choice > len(expenses):
        print("Invalid expense number")
        return
    expenses.pop(choice - 1)
    with open("expenses.txt", "w") as file:
        file.writelines(expenses)

    print("Expense deleted successfully!")

def search_expense():
    category = input("Enter category: ")
    found = False
    with open("expenses.txt","r") as file:
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            if category.strip().lower() == data[0].strip().lower():
                found = True
                if len(data) == 3:
                    print(data[0].strip().title(), "|", data[1], "|", data[2])
                else:
                    print(data[0].strip().title(), "|", data[1])
        if found == False:
            print("No expenses found")
                
def filter_by_date():
    search_date = input("Enter date(YYYY-MM-DD): ")
    try:
        datetime.strptime(search_date, "%Y-%m-%d")
    except ValueError:
        print("Please enter a valid date in YYYY-MM-DD format")
        return
    found = False
    with open("expenses.txt","r") as file:
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            if  len(data) == 3 and search_date == data[2]:
                found = True
                print(data[0],"|",data[1],"|",data[2])

    if found == False:
        print("No expenses found")
def total_expense():
    total = 0
    with open("expenses.txt","r") as file: 
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            amount = int(data[1])
            total = total + amount
            
    print("Total Spending = ", total)

def edit_expense():
    
    expenses = load_expenses()
    if not expenses:
        print("No expenses available")
        return
    count = 1
    for line in expenses:
        data = line.strip().split(",")
        if len(data) == 3:
            print(count,".",data[0],"|",data[1],"|",data[2])
        else:
            print(count,".",data[0],"|",data[1])
        count += 1
    try:
        edit = int(input("Enter the expense number to edit: "))
    except ValueError:
        print("Please enter a valid number")
        return
    if edit < 1 or edit > len(expenses):
        print("Invalid expense number")
        return
    selected = expenses[edit - 1]
    data = selected.strip().split(",")
    print("1. Edit Category")
    print("2. Edit Amount")

    choice = input("What do you want to edit? ")
    if choice == "1":
        new_category = input("Enter new category: ").strip().title()
        if new_category.strip() == "":
            print("Category cannot be empty")
            return
        data[0] = new_category

    elif choice == "2":
        new_amount = input("Enter new amount: ")
        try:
            new_amount = int(new_amount)
            if new_amount <= 0:
                print("Amount must be positive")
                return
        except ValueError:
            print("Please enter a valid number")
            return

        data[1] = str(new_amount)

    else:
        print("Invalid choice")
        return
    expenses[edit - 1] = ",".join(data) + "\n"
    with open("expenses.txt", "w") as file:
        file.writelines(expenses)

    print("Expense updated successfully!")
    


    
    
def category_summary():
    summary = {}
    with open("expenses.txt","r") as file:
        for line in file:
            if line.strip() == "":
                continue
    
            data = line.strip().split(",")
            category = data[0].strip().title()
            amount = int(data[1])
            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount
    
    
    print("\nCategory Summary:")
    for category,amount in summary.items():
        print(category,"=",amount)
def load_expenses():
    with open("expenses.txt", "r") as file:
        expenses = [line for line in file.readlines() if line.strip() != ""]

    return expenses

open("expenses.txt", "a").close()
def menu():
    while True:
        print("1.Add Expense")
        print("2.View Expenses")
        print("3.Total Expenses")
        print("4.Category Summary")
        print("5.Delete Expense")
        print("6.Search Expense")
        print("7.Filter Expenses by Date")
        print("8.Edit Expense")
        print("9.Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expense()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            search_expense()
        elif choice == "7":
            filter_by_date()
        elif choice == "8":
            edit_expense()
        elif choice == "9":
            break
        else:
            print("Invalid choice.Please select 1-9.")
if __name__ == "__main__":
    menu()