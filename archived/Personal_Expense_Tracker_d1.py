#python 
import json
class ExpenseTracker:
   def __init__(self, expense, amount, category):
      expense = {
    "amount": 25.50,
    "category": "food",
    "description": "lunch"
}
   def add_expense(self, expense, amount, category):
      if category in self.expenses:
         self.expenses[category] += amount
      else:
         self.expenses[category] = amount

   def user_input(self):
       print("Expense Tracker!")
       print("[1] Add Expense")
       print("[2] View Expenses")
       print("[3] View Total")
       print("[4] Exit")

   while True:
      option = input("\nSelect Option: ")
      if option == '1':
         amount = float(input("Enter the amount: "))
         category = input("Enter category: ")
         description = input("Enter description: ")
         self.add_expense(amount, category, description)
         print(f"Added expense: ${amount} under '{category}' category.")
      elif option == '2':
         continue   
      elif option == '3':
         continue  
      elif option == '4':
         print("Goodbye!")
         break
      else:
         print("Invalid action. Please try again.")

## {amount:.2f}

# perform option 1 add expense

##def option1():
	##amount = int(input("\nInput Amount.:")





# Creating a dictionary
expense = {"amount": "xx","category": "yy","description": "zz"}
print (expense)
print (expense["amount"])
print (expense["category"])
print (expense["description"])

# Add a timestamp
import datetime
current_time = datetime.datetime.now()

now = datetime.now()
date_string = now.strftime("%Y-%m-%d %H:%M:%S")
