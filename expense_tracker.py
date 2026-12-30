from pathlib import Path
import json
from datetime import datetime
DATA_FILE= Path(__file__).parent / "expense_tracker.json"

def load_expenses():
    try:
        with open(DATA_FILE,"r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return [] 

def save_expenses(expenses):
    with open (DATA_FILE,"w") as f:
        json.dump(expenses, f, indent=2)
def add_expenses(expenses):
    try:
        amount= float(input("Enter the amount you spent today:"))
        if amount<=0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Invalid amount!")
        return
    category = input("In which category do you want the following amount to saved in(Food, Transport, Books, Games, Others):").strip()
    today = datetime.now().strftime("%Y-%m-%d")
    note = input("What was it actually for:")
    expense = {"date" : today,
            "amount" : amount,
            "category" : category,
            "note" :  note}
    confirmation = input("Do you want to save the following detail(y/n): ").strip().lower()
    if confirmation == 'y':
        expenses.append(expense)
        save_expenses(expenses)
        print("The expense track is saved successfully")
    else:
        print("The expense track is not saved.")

def view_expenses(expenses):
    try:
        load_expenses()
        if not expenses:
            print("")
            return
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. {exp["date"]}, {exp["category"]}, {exp["amount"]:.2f}, {exp["note"]}")
                
    except FileNotFoundError:
        print ("The file was not found.")

def show_summary(expenses):
    if not expenses:
        print("No records were found.")
        return
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total spent : {total:.2f}")
    totals_by_category = {}
    for exp in expenses:
        cat = exp["category"]
        amt = exp["amount"]
        totals_by_category[cat] = totals_by_category.get(cat,0) + amt
    for cat, cat_total in totals_by_category.items():
        print(f"Category : {cat}; Category_total : {cat_total:.2f}")
if __name__ == '__main__':
    expenses = load_expenses()
    while True:
        
        print("""What do you want to do today?
        1. Add Expense
        2. View All Expenses
        3. Total / Summary
        4. Quit""")
        objective = input("Choose your option(1/2/3/4): ").strip()
        if objective == "1":
            add_expenses(expenses)
        elif objective == '2':
            view_expenses(expenses)
        elif objective == "3":
            show_summary(expenses)
        elif objective =='4':
            print("Quiting.")
            break
        else: 
            print("Invalid input.")