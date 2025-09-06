from expense import Expense
import calendar
import datetime


def main():
    print(f"Running Expense Tracker!")
    expense_file_path = "expenses.csv"
    budget =  2000

    #get user to enter the expense.
    expense = get_user_expense()
    

    # write their expense to a file.
    save_expense_to_file(expense, expense_file_path)

    # read file and summarize expense.
    summaries_expense(expense_file_path, budget)

  


def get_user_expense():
    print(f"getting user expense")
    expense_name = input("Enter expense name: ")
    expense_amount =float(input("Enter expense amount: ")) 

    print(f"you've entered {expense_name},{expense_amount}")

    expense_catagories = [
        "Food","Home","work","Fun","Misc"
    ]

    while True:
        print("select a category: ")
        for i, category_name in enumerate(expense_catagories):
            print(f" {i + 1}. {category_name}")
        
        value_range = f"[1- {len(expense_catagories)}]"

        selected_index = int(input(f"Enter a category numbers{value_range}: ")) -1

        if selected_index in range(len(expense_catagories)):
           selected_category = expense_catagories[selected_index]
           new_expense = Expense(name=expense_name, category = selected_category, amount = expense_amount)
           return new_expense
        else:
            print("invalid category, please select the valid one")
          
        
   

def save_expense_to_file(expense, expense_file_path):
    print(f"saving user expense: {expense} to {expense_file_path}")
    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name}, {expense.amount},{expense.category} \n")

   

def summaries_expense(expense_file_path, budget):
    print(f"summaries expense")
    expenses: list[Expense] = []
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        for line in lines:
            stripped_line = line.strip()
            expense_name, expense_amount, expense_category  = stripped_line.split(",")
            print(expense_name, expense_amount, expense_category)
            line_expense = Expense(name=expense_name, 
             amount=float(expense_amount), 
             category=expense_category
             )
            
            expenses.append(line_expense)
    
    amount_by_category = {}
    for expense in expenses:
        key = expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount

    print("Expenses BY Category : ")
    for key, amount in amount_by_category.items():
        print(f" {key}: rs{amount:.2f}")

    total_spent = sum([expense.amount for expense in expenses])
    print(f"you've spent: rs {total_spent: .2f} ")

    remaning_budget = budget - total_spent
    print(f"Budget Remaining: rs {remaning_budget: .2f}")

    now = datetime.datetime.now()

    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day

    print("Remaining days in the current month: ", remaining_days)

    if remaining_days == 0:
        print("Budget period is over. No daily budget can be calculated.")
        return
    


    daily_budget = remaning_budget / remaining_days
    print(green(f" Budget per Day: rs{daily_budget: .2f}"))



def green(text):
    return f"\033[92m{text}\033[0m"

    

if __name__ == "__main__":
    main()
