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

#-----------------------------------------------------------------------
#   cutoff date
#-----------------------------------------------------------------------
# we need to import datetime again if not done outside of a timestamp function
from datetime import datetime,timedelta
#def cut_off_date():    # function put into view recent function instead
   # cutoff = datetime.now() - timedelta(days=7)
    #date_string = cutoff.strftime("%Y-%m-%d %H:%M:%S")
   # return date_string


#-----------------------------------------------------------------------
#   showing menu
#-----------------------------------------------------------------------

def show_menu():
    print("Welcome to Expense Tracker!")
    print("[0] Exit")
    print("[1] Add Expense")
    print("[2] View All Expenses")
    print("[3] View Total")
    print("[4] View By Category")    
    print("[5] Search Expenses")
    print("[6] View Range")
    print("[7] Delete an Expense")
    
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
    # dont capitalize keys here to display them capitalized in table. otherwise the terms will have to be capilized everywhere.
    expense_item = {
        "date": datetime_now_stamp(),
        "amount": amount,
        "category": category,
        "description": description        
    }

    #list apend dictionary into list.
    expenses.append(expense_item)    
    print(f"Added expense: ${amount} under '{category}' category.")
    
#-----------------------------------------------------------------------
#   option [2] View All Expenses
#-----------------------------------------------------------------------
def view_expenses():
    
    print("Your Expenses:")      
    print(tabulate(expenses,headers="keys", tablefmt="grid"))
    # note key without s does not work for headers.
    # dont capitalize keys where they are defined in expense_item dictionary. find a way to display them capitalized somehow else.

#-----------------------------------------------------------------------
#   option [3] View Total
#-----------------------------------------------------------------------
def add_up_expenses():
    print("Total Expenses Amount")
    total_expenses = sum(expense["amount"] for expense in expenses)    
    print("${:.2f}".format(total_expenses))
    return(total_expenses)
    write_JSON()

#-----------------------------------------------------------------------
#   option [4] View By Category
#-----------------------------------------------------------------------
# use the track totals per category function when activated in option 3
def view_categories():
    category_totals = {}
    for expense in expenses:
        category = expense['category']
        if category in category_totals:
            category_totals[category] += expense['amount']
        else:
            category_totals[category] = expense['amount']

    cat_totals_list = []
    for category, total in category_totals.items():
        cat_totals_list.append([category, total]) 
    
   # adding a totals row
    cat_totals_list.append(["total", add_up_expenses()])
    #cat_total.append(cat_total_dict)
    # note tabulate works for lists or multiple dictionaries. doesnt work with one dictionary.
    headers = ["Category","Totals"] #note this is display headers so they do not have to match previous category key refrenced with lower case.
    # note the list created appended items as one list (category, total). can define headers here because there are no key now.
    print(tabulate(cat_totals_list,headers = headers, tablefmt="grid")) #note headers can just be replaced with ["Category","Totals"] here
    write_JSON()
   
    


#-----------------------------------------------------------------------
#  option [5] Search by description term
#-----------------------------------------------------------------------
# menue item search triggers a function. asks user for search term. creates a temp list in function based on that term and displays a table with results.
def search_expenses():
    search_term = input("Enter description search term: ").lower()
      
    searched_list = [expense for expense in expenses if search_term in expense['description'].lower()]   
    #print(searched_list)    
    print(tabulate(searched_list,headers = "keys", tablefmt="grid"))
    write_JSON()

#-----------------------------------------------------------------------
#   option [6] View last 7 days
#-----------------------------------------------------------------------

def view_recent():
    while True:        
        try:
            input_days = int(input("Select Number of Days in Range: "))
            print(f" {input_days} Day(s) Selected.")
            break
                    
        except ValueError:
            print("Invalid entry. Please try again.")
       
    recent = []
    for expense in expenses:
        expense_date = datetime.strptime(expense['date'], "%Y-%m-%d %H:%M:%S")
        cutoff = datetime.now() - timedelta(days=input_days)
        #date_string = cutoff.strftime("%Y-%m-%d %H:%M:%S")
        if expense_date >= cutoff:
            recent.append(expense)

#need to add up those recent expenses and add total to list and table    
    recent_total = (sum(expense["amount"] for expense in recent))
   # return(recent_total)
    recent_total_dict = {"date":'total',"amount":recent_total,"category":"","description":""}
    recent.append(recent_total_dict)
    #recent.append(["Total", 'recent_total', '', ''])
   # recent.append(sum(expense["amount"] for expense in recent))   
    
    #print(recent)
    print(tabulate(recent,headers = "keys", tablefmt="grid"))
    write_JSON()

#-----------------------------------------------------------------------
#   option [7] Delete an Expense
#-----------------------------------------------------------------------
def delete_expense():    
    print("Displaying all Expenses")    
    numbered_list = []    
    for number, expense in enumerate(expenses, start=1): #enumerate starts at 0 but lenght does not so need -1 to correct. (enumerate(list, start=1)))
        numbered_expenses = {
            "number": number,
            "date": expense['date'],
            "amount": expense['amount'],
            "category": expense['category'],
            "description": expense['description']
            }
                
        numbered_list.append(numbered_expenses)

    print(tabulate(numbered_list,headers = "keys", tablefmt="grid"))
        
    removed_expense_list = []
    while True:        
        try:
            choice = int(input("Select Expense Number to Delete: "))
            if 1<=choice<= len(expenses): #note enumerate starts at 0 but lenght does not so need -1 to correct. unless enumerate start=1
                print(f"Expense Number {choice} deleted.")
                #print(expenses[choice-1])
                removed_expense = expenses.pop(choice-1)   #list still starts with 0 even if enumerate was directed to start with 1
                removed_expense_list.append(removed_expense)                               
                print(tabulate(removed_expense_list,headers = "keys", tablefmt="grid"))
                write_JSON()
                break
            else:
                print("Number out of range. Please try again.")           

        except ValueError:
            print("Invalid entry. Please try again.")

         
      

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
        add_up_expenses() 
    elif option == '4':        
        view_categories()  
    elif option == '5':
        search_expenses() 
    elif option == '6':
        view_recent()  
    elif option == '7':
        delete_expense()                
    elif option == '0':        
        write_JSON()     
        print("Goodbye.")
        break
    else:
         print("Invalid action. Please try again.")

