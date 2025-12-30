import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def init_file():
    try:
        with open(FILE_NAME, "x", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Note"])
    except FileExistsError:
        pass


def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")

    category = input("Enter category (Food, Travel, Rent, etc): ")
    amount = float(input("Enter amount: "))
    note = input("Enter note: ")

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount, note])

    print("✅ Expense added!")


def view_expenses():
    print("\n--- All Expenses ---")
    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            print(row)


def monthly_summary():
    month = input("Enter month (YYYY-MM): ")
    total = 0

    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Date"].startswith(month):
                total += float(row["Amount"])

    print(f"📅 Total expense for {month}: ₹{total}")


def category_summary():
    summary = {}

    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cat = row["Category"]
            amt = float(row["Amount"])
            summary[cat] = summary.get(cat, 0) + amt

    print("\n--- Category Summary ---")
    for k, v in summary.items():
        print(f"{k}: ₹{v}")


def main():
    init_file()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❗Invalid choice")

if __name__ == "__main__":
    main()
