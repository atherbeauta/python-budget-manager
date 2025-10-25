# budget_manager.py
import csv
import math
from datetime import datetime

# ---------- Data Structures ----------
budget_data = {
    "income": [],
    "expenses": []
}

# ---------- Functions ----------
def add_income(amount, source, date=None):
    """Add an income entry to the budget."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    budget_data["income"].append({"amount": float(amount), "source": source, "date": date})

def add_expense(amount, category, date=None):
    """Add an expense entry to the budget."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    budget_data["expenses"].append({"amount": float(amount), "category": category, "date": date})

def calculate_total_income():
    """Return total income."""
    return sum(item["amount"] for item in budget_data["income"])

def calculate_total_expenses():
    """Return total expenses."""
    return sum(item["amount"] for item in budget_data["expenses"])

def calculate_balance():
    """Return the balance between income and expenses."""
    return math.floor(calculate_total_income() - calculate_total_expenses())

def list_expenses_by_category(category):
    """List expenses filtered by category."""
    return [e for e in budget_data["expenses"] if e["category"].lower() == category.lower()]

def display_budget_summary():
    """Display a summary of the current budget."""
    total_income = calculate_total_income()
    total_expenses = calculate_total_expenses()
    balance = calculate_balance()

    print("\n---- Budget Summary ----")
    print(f"Total Income:   ${total_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Balance:        ${balance:.2f}")
    if balance < 0:
        print("⚠️ Warning: You are over budget!")
    else:
        print("✅ You are within your budget.")

def save_budget_data(filename="budget_data.csv"):
    """Save income and expenses to a CSV file."""
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "Amount", "Category/Source", "Date"])
        for inc in budget_data["income"]:
            writer.writerow(["Income", inc["amount"], inc["source"], inc["date"]])
        for exp in budget_data["expenses"]:
            writer.writerow(["Expense", exp["amount"], exp["category"], exp["date"]])

def load_budget_data(filename="budget_data.csv"):
    """Load income and expenses from a CSV file."""
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            budget_data["income"].clear()
            budget_data["expenses"].clear()
            for row in reader:
                if row["Type"] == "Income":
                    add_income(row["Amount"], row["Category/Source"], row["Date"])
                elif row["Type"] == "Expense":
                    add_expense(row["Amount"], row["Category/Source"], row["Date"])
    except FileNotFoundError:
        print("No saved data found.")

def main():
    """Main interactive menu."""
    print("Welcome to Personal Budget Manager!")
    while True:
        print("\nMenu:")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Budget Summary")
        print("4. Save Data")
        print("5. Load Data")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            amount = input("Enter income amount: ")
            source = input("Enter income source: ")
            add_income(amount, source)
        elif choice == "2":
            amount = input("Enter expense amount: ")
            category = input("Enter expense category: ")
            add_expense(amount, category)
        elif choice == "3":
            display_budget_summary()
        elif choice == "4":
            save_budget_data()
            print("Data saved successfully.")
        elif choice == "5":
            load_budget_data()
            print("Data loaded successfully.")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
