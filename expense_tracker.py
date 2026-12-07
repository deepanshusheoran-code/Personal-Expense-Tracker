"""
Personal Expense Tracker (small version)
Course : Computational Thinking and Programming (2026CSAE100)
Student: Deepanshu (S26CSEU0254), Batch 8, Bennett University
"""
import csv

DATA_FILE = "expenses.csv"
CATEGORIES = ("Food", "Travel", "Shopping", "Education", "Other")
MONTHLY_BUDGET = 5000


class Expense:
    """One expense. Data is private; amount is checked before it is stored."""

    def __init__(self, date, category, amount):
        self.__date = date.strip()
        self.__category = category.strip().title()
        if self.__category not in CATEGORIES:
            raise ValueError("Category must be one of: " + ", ".join(CATEGORIES))
        self.set_amount(amount)

    def set_amount(self, amount):
        amount = float(amount)                 # ValueError if not a number
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.__amount = amount

    def get_amount(self):
        return self.__amount

    def get_category(self):
        return self.__category

    def get_kind(self):
        return "One-time"

    def info(self):
        return f"{self.__date}  {self.__category:<10} Rs.{self.__amount:>7.2f}  ({self.get_kind()})"

    def to_row(self):
        return [self.__date, self.__category, self.__amount, self.get_kind()]


class RecurringExpense(Expense):
    """Child class: an expense that repeats every month (e.g. recharge)."""

    def get_kind(self):
        return "Recurring"


def load_expenses():
    expenses = []
    try:
        with open(DATA_FILE, newline="") as f:
            for row in csv.reader(f):
                try:
                    cls = RecurringExpense if row[3] == "Recurring" else Expense
                    expenses.append(cls(row[0], row[1], row[2]))
                except (ValueError, IndexError):
                    pass                       # skip a damaged row
    except FileNotFoundError:
        print("No saved file found. Starting fresh.")
    return expenses


def save_expenses(expenses):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        for e in expenses:
            writer.writerow(e.to_row())


def add_expense(expenses):
    try:
        date = input("Date (YYYY-MM-DD): ")
        category = input("Category " + str(CATEGORIES) + ": ")
        amount = input("Amount (Rs.): ")
        repeat = input("Repeats every month? (y/n): ").lower() == "y"
        cls = RecurringExpense if repeat else Expense
        expenses.append(cls(date, category, amount))
        save_expenses(expenses)
        print("Expense saved.")
    except ValueError as err:
        print("Invalid input:", err)


def category_totals(expenses):
    totals = {}
    for e in expenses:
        totals[e.get_category()] = totals.get(e.get_category(), 0) + e.get_amount()
    return dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))


def budget_status(expenses):
    total = sum(e.get_amount() for e in expenses)
    percent = round(total / MONTHLY_BUDGET * 100, 1)
    if percent > 100:
        status = "OVER BUDGET"
    elif percent >= 80:
        status = "WARNING"
    else:
        status = "OK"
    return total, percent, status


def main():
    expenses = load_expenses()
    while True:
        print("\n1.Add  2.View all  3.Category totals  4.Budget check  5.Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            for i, e in enumerate(expenses, 1):
                print(f"{i:>2}. {e.info()}")
        elif choice == "3":
            for cat, amt in category_totals(expenses).items():
                print(f"{cat:<10}|{'#' * int(amt / 100)} Rs.{amt:.0f}")
        elif choice == "4":
            total, percent, status = budget_status(expenses)
            print(f"Spent Rs.{total:.0f} of Rs.{MONTHLY_BUDGET} ({percent}%) -> {status}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please enter 1 to 5.")


if __name__ == "__main__":
    main()
