#python 
from tabulate import tabulate
import json

#-----------------------------------------------------------------------
#   opening expenses json file
#-----------------------------------------------------------------------
try:
    with open('expenses.json', 'r') as file:
        expenses = json.load(file)
except FileNotFoundError:
    print("Expenses file not found. Blank list created.")
    expenses = [] # makes an empty list
except json.JSONDecodeError:
    print("Issue loading Expenses file. File empty or invalid JSON file. Blank Expenses list created.")
    expenses = []
except ValueError:
    print("Invalid expense item. Blank list created.")
    expenses = []
except PermissionError:
    print("Need permission to access Expenses file. Blank Expenses list created.")
    expenses = []

#-----------------------------------------------------------------------
#   opening budget json file
#-----------------------------------------------------------------------
try:
    with open('budgets.json', 'r') as file:
        budgets = json.load(file)
except FileNotFoundError:
    print("Budgets file not found. Blank list created.")
    budgets = [] # makes an empty list
except json.JSONDecodeError:
    print("Issue loading Budgets file. File empty or invalid JSON file. Blank Budgets list created.")
    budgets = []
except ValueError:
    print("Invalid expense item. Blank list created.")
    budgets = []
except PermissionError:
    print("Need permission to access Budgets file. Blank Budgets list created.")
    budgets = []

#-----------------------------------------------------------------------
#   timestamp
#-----------------------------------------------------------------------

from datetime import datetime
def datetime_now_stamp():    
    now = datetime.now()
    date_string = now.strftime("%Y-%m-%d %H:%M:%S")
    return date_string

# importing time delta to allow time change functions
from datetime import datetime,timedelta



#-----------------------------------------------------------------------
#   showing menu
#-----------------------------------------------------------------------

def show_menu():
    print("")
    print("Welcome to Expense Tracker!")
    print("[0] Exit")
    print("[1] Add Expense")
    print("[2] View All Expenses")
    print("[3] View Total")
    print("[4] View By Category")    
    print("[5] Search Expenses")
    print("[6] View Range")
    print("[7] Delete an Expense")
    print("[8] Set Category Budget")
    print("[9] View Category Budgets")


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
#   option [4] View All Time Totals By Category
#-----------------------------------------------------------------------
# use the track totals per category function when activated in option 4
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

    total_expenses = sum(expense["amount"] for expense in expenses)
   # adding a totals row
    cat_totals_list.append(["total", total_expenses])
    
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
#   option [6] View last [x] days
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
#   option [8] Set Category Monthly Budget
#-----------------------------------------------------------------------

def set_category_budget():    
    
    valid_category = ["food", "transport", "entertainment", "bills", "other"]
# note to avoid loops inside loops
    while True:  
        category = input("Enter budget category (Food, Transport, Entertainment, Bills, Other): ").lower()
        if category in valid_category:
            break    # note return would stop the rest of the function.                            
        else:
            print("Invalid category. Please try again.")

# check if budget exists to avoid duplicates. 
# note answer doesnt exist if continue is selected. need a cause and effect flag.
    flag = None
    for budget in budgets:       # for goes through each item. else not needed.         
                if budget["category"] == category:
                    flag = budget # this sets the dictionary item (budget) to the variable flag
                    break                   
                   
# overide or use existing budget. used when variable flag is activated
    
    if flag:
        print(f" A monthly budget of ${flag['amount']} already exists for {category} category.")
        while True:
            answer = input("Override or Continue with amount?: ").lower()

            if answer == "override":
                budgets.remove(flag) 
        # note that category is just a word IE food. budget is the dictionary item.
                break # return here would skip next loop of adding amount.

     # note .pop looks for integer or index to remove, not string.                
            elif answer == "continue":
                return
     # note break would end the loop but continue to while loop of adding budget amount.
            else:
                print("Invalid option. Please try again.")
        

# input budget amount 
    while True:        
        try:
            amount = float(input("Enter monthly budget amount: "))
            print(f" ${amount} budget entered in {category} category.")
            break            

        except ValueError:
            print("Invalid number. Please try again.")

    cat_budget = {      
        "category": category,
        "amount": amount              
    }
    
    budgets.append(cat_budget)  
        
    write_budget_JSON()
    

#-----------------------------------------------------------------------
#   option [9] View Category Monthly Budget
#-----------------------------------------------------------------------        
def view_category_budget():    
#display all categorys totals for current month. month is 7th character, dispay all expenses that match those 7 characters. note date object cannot be spliced.
# date time is best writen to JSON as string but needs to be date object to work with.   
    
    month_expenses = []
    for expense in expenses:
        now = datetime.now()
        date_string = now.strftime("%Y-%m-%d %H:%M:%S")
        
        # convert date string to datetime object with strptime
        #expense_date = datetime.strptime(expense['date'], "%Y-%m-%d %H:%M:%S")

        expense_date = (expense['date'])[:7]              
        month_now = date_string[:7] # shows 7 digits including dashes "2024-01"
       
        if expense_date == month_now:
            month_expenses.append(expense)
    #print(tabulate(month_expenses,headers = "keys", tablefmt="grid"))


    month_category_totals = {}
    for expense in month_expenses:
        category = expense['category']
        if category in month_category_totals:
            month_category_totals[category] += expense['amount']
            
        else:
            month_category_totals[category] = expense['amount']

   
    month_category_totals_list = []
    for category, amount in month_category_totals.items():
        month_category_totals_list.append([category, amount])

    #print(tabulate(month_category_totals_list,headers = "keys", tablefmt="grid")) # keys dont work, listed as 0 and 1

    
   # print(tabulate(budgets,headers = "keys", tablefmt="grid"))
   # print(month_category_totals)
   # print(month_category_totals['bills'])      
    
    #-------------------
    # remaining amount each month. month_expenses already is list of months expenses. need just cat and amount to compare to budget list.
    # need to find find the same category in each list and do difference math between those.
    #     month_category_totals is a dictionary of categories: amounts. values can be accessed with month_category_totals['bills']

    # if budget category value is None, need an error or no budget response in the table.

  ##  searched_list = [expense for expense in expenses if search_term in expense['description'].lower()] 
    
                    
    #print(remaining)
   # remaining_list = []
   # for category, remaining in remaining.items():
   #     remaining_list.append(category, remaining)        
    
    #print(remaining_list)
    all_category = ["food", "transport", "entertainment", "bills", "other"]
            
    budget_stats = []  
    for category in all_category:
        spent = month_category_totals.get(category, 0)
        budget = 0
        for item in budgets:
            if item['category'] == category:
                budget = item['amount']
                break
                
        if budget == 0:
            stats_dict = {
        "category" : category,
        "budget" : "No Budget", # note that .get wont work on list even if list has dictionaries. need to loop through list
        "spent" : spent,    # note .get works with dictionary but not with list directly
        "remaining" : "N/A",
        "perc used" : "N/A",
        "status" : "N/A"
        }
        else:
            stats_dict = {
        "category" : category,
        "budget" : f"${budget:.2f}", # note that .get wont work on list even if list has dictionaries. need to loop through list
        "spent" : f"${spent:.2f}",    # note .get works with dictionary but not with list directly
        "remaining" : f"${budget - spent if budget else 0:.2f}",
        "perc used" : f"{(spent / budget)*100 if budget else 0:.2f}",
        "status" : "⚠️" if spent > budget else "✅"
        }
            
        budget_stats.append(stats_dict)           
   
    print(tabulate(budget_stats,headers = "keys", tablefmt="grid"))
        
   # write_budget_JSON()



#-----------------------------------------------------------------------
#   function to write to expenses json
#-----------------------------------------------------------------------
def write_JSON():
    with open('expenses.json', 'w') as file:
        json.dump(expenses, file, indent=4)
        # note expenses is just variable name not specific. text is used often

#-----------------------------------------------------------------------
#   function to write to budgets json
#-----------------------------------------------------------------------
def write_budget_JSON():
    with open('budgets.json', 'w') as file:
        json.dump(budgets, file, indent=4)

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
    elif option == '8':
        set_category_budget()
    elif option == '9':
        view_category_budget()   
    elif option == '0':        
        write_JSON()
        write_budget_JSON()     
        print("Goodbye.")
        break
    else:
         print("Invalid action. Please try again.")

