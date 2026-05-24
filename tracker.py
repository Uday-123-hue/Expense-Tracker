import csv
import pandas as pd
from datetime import datetime

def add_expense(amount, category):
    date = datetime.now().strftime("%Y-%m-%d")
    with open("expenses.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])
    print("Expense added successfully!")

def show_report():
    try:
        df = pd.read_csv("expenses.csv", names=["Date", "Category", "Amount"])
        df["Amount"] = df["Amount"].astype(float)

        print("\nTotal Expenses:", df["Amount"].sum())
        print("\nCategory-wise Report:")
        print(df.groupby("Category")["Amount"].sum())
    except FileNotFoundError:
        print("No expenses recorded yet!")

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. Show Report")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        amount = input("Enter expense amount: ")
        category = input("Enter category (Food/Travel/Other): ")
        add_expense(amount, category)
    elif choice == "2":
        show_report()
    elif choice == "3":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
