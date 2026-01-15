#python 
from tabulate import tabulate
import json

#-----------------------------------------------------------------------
#   opening json file
#-----------------------------------------------------------------------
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
    print("Need permission to access file. Blank list created.")
    expenses = []

#-----------------------------------------------------------------------
#   timestamp
#-----------------------------------------------------------------------

from datetime import datetime
def datetime_now_stamp():    
    now = datetime.now()
    date_string = now.strftime("%Y-%m-%d %H:%M:%S")
    return date_string
    
#make datetime a variable called now to use mulitple times

#-----------------------------------------------------------------------
#   showing menu
#-----------------------------------------------------------------------

def show_menu():
    print(" Expense Tracker!")
    print("[0] Exit")
    print("[1] Add Expense")
    print("[2] View All Expenses")
    print("[3] View By Category")
    print("[4] View Total")
    
#-----------------------------------------------------------------------
#   option [1] Add Expense
#-----------------------------------------------------------------------
def add_expense():
    while True:        
        try:
            amount = float(input("Enter the amount: "))
            break            

        except ValueError:
            print("Invalid number. Please try again.")
                   
# note valid answers should be case sensive of how we want stored. user input can be converted.
    valid_category = ["food", "transport", "entertainment", "bills", "other"]
    while True:
        #.lower() converts input to lower case.
        category = input("Enter category (Food, Transport, Entertainment, Bills, Other): ").lower()
        if category in valid_category:
            break
        else:
            print("Invalid Category. Please try again.")
              

    description = input("Enter description: ")    
   
    #make gen expense dictionary
    expense_item = {
        "Date": datetime_now_stamp(),
        "Amount": amount,
        "Category": category,
        "Description": description        
    }

    #list apend dictionary into list.
    expenses.append(expense_item)    
    print(f"Added expense: ${amount} under '{category}' category.")
    
#-----------------------------------------------------------------------
#   option [2] View All Expenses
#-----------------------------------------------------------------------
def view_expenses():
    
    print("Your Expenses:")  
    print(tabulate(expenses,headers = "keys", tablefmt="grid"))
    # note key without s does not work for headers.
    
#-----------------------------------------------------------------------
#   option [3] View By Category
#-----------------------------------------------------------------------
# use the track totals per category function when activated in option 3
def view_categories():
    food_total = sum(
        item["amount"] for item in expenses 
        if item["category"] == "food"
    )
    # note this meathod of sum only sums inputs as case sensitive food, not Food or FOOD
    transport_total = sum(
        item["amount"] for item in expenses 
        if item["category"] == "transport"
    )  
    entertainment_total = sum(
        item["amount"] for item in expenses 
        if item["category"] == "entertainment"
    )      
    bills_total = sum(
        item["amount"] for item in expenses 
        if item["category"] == "bills"
    )   
    other_total = sum(
        item["amount"] for item in expenses 
        if item["category"] == "other"
    )  
 ### Challenge make the category names display with capital first letters even though they're stored lowercase?   
    cat_total_dict = {              
        "Food": food_total,        
        "Transport": transport_total,
        "Entertainment": entertainment_total,
        "Bills": bills_total,
        "Other": other_total,
        "Total": add_up_expenses()
    }
    
# note that if tabulate pulls headers from keys, headers are going to display exactly how keys are defined in dict setup.
# need to make inputs non case sensitive
    cat_total = []
    for category, total in cat_total_dict.items():
        cat_total.append([category, total]) 
    #cat_total.append(cat_total_dict)
    # note tabulate works for lists or multiple dictionaries. doesnt work with one dictionary.
    print(tabulate(cat_total,headers = ["Category", "Totals"], tablefmt="grid"))
    #print(tabulate(cat_total,headers = ["Category", "Total"], tablefmt="grid"))

#-----------------------------------------------------------------------
#   option [4] View Total
#-----------------------------------------------------------------------
def add_up_expenses():
    print("Total Expenses Amount")
    total_expenses = sum(item["amount"] for item in expenses)    
    print("${:.2f}".format(total_expenses))
    return(total_expenses)

#-----------------------------------------------------------------------
#   function to write to json
#-----------------------------------------------------------------------
def write_JSON():
    with open('expenses.json', 'w') as file:
        json.dump(expenses, file, indent=4)
        # note expenses is just variable name not specific. text is used often

#-----------------------------------------------------------------------
#   # while loop to get user input
#-----------------------------------------------------------------------

while True:
    show_menu()
    option = input("\nSelect Option: ")    
    if option == '1':
        add_expense()
        write_JSON()       
    elif option == '2':
        view_expenses()   
    elif option == '3':        
        view_categories() 
    elif option == '4':
        add_up_expenses()     
    elif option == '0':        
        write_JSON()     
        print("Goodbye.")
        break
    else:
         print("Invalid action. Please try again.")

