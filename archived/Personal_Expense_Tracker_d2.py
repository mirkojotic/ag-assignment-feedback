#python 
import json
try:
    with open('expenses.json', 'r') as file:
        expenses = json.load(file)
except FileNotFoundError:
    print("File not found. Blank list created.")
    expenses = [] # makes an empty list
except json.JSONDecodeError:
    print("Issue loading file. File empty or invalid JSON file. Blank list created.")
    expenses = []
except ValueError:
    print("Invalid expense item. Blank list created.")
    expenses = []
except PermissionError:
    print("Need permission to read file. Blank list created.")
    expenses = []

from datetime import datetime
def datetime_now_stamp():    
    now = datetime.now()
    date_string = now.strftime("%Y-%m-%d %H:%M:%S")
    return date_string

    
#make datetime a variable called now to use mulitple times

#create empty list
#expenses = []
# this is not needed anymore, will be created if json file doesnt exist

#showing menu
def show_menu():
    print(" Expense Tracker!")
    print("[1] Add Expense")
    print("[2] View Expenses")
    print("[3] View Total")
    print("[4] Exit")

# use the add expense function when activated in option 1
def add_expense():
    amount = float(input("Enter the amount: "))
    category = input("Enter category (eg., Food, Transport, Entertainment, Bills, Other): ")    
    description = input("Enter description: ")    
    #make dictionary
    expense_item = {
        "date": datetime_now_stamp(),
        "amount": amount,
        "category": category,
        "description": description        
    }
    #list apend dictionary into list.
    expenses.append(expense_item)
    print(f"Added expense: ${amount} under '{category}' category.")
    

# use the add expense item function when activated in option 2
def view_expenses():
    #for dictionary in list. note first term is just a variable, not nesssarily the dict
    print("Your Expenses:")
    for expense_item in expenses:
        
        # make sure to use " " around each dictionary key because each key value is not a defined variable. IE "amount" is defined but amount is not.
        print(f"Date: {expense_item["date"]}. Amount: ${expense_item["amount"]}. Category: {expense_item["category"]}. Description: {expense_item["description"]}.")

# use the sum up amounts from expenses function when activated in option 3
def sum_expenses():
    print("Total Expenses Amount")
    total_expenses = sum(item["amount"] for item in expenses)
    print("${:.2f}".format(total_expenses))
    #print(expense_item["amount"])

def write_JSON():
    with open('expenses.json', 'w') as file:
        json.dump(expenses, file, indent=4)
        # note expenses is just variable name not specific. text is used often


#def read_JSON:
    #with io.open('save.py') as data_file:
       # data_loaded = json.load(data_file)


# while loop to get user input
while True:
    show_menu()
    option = input("\nSelect Option: ")    
    if option == '1':
        add_expense()
        write_JSON()       
    elif option == '2':
        view_expenses()   
    elif option == '3':
        sum_expenses()  
    elif option == '4':        
        write_JSON()     
        print("Goodbye.")
        break
    else:
         print("Invalid action. Please try again.")

         #total = sum(expense['amount'] for expense in expenses)



