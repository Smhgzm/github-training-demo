"""A tiny expense tracker for learning Git and GitHub."""

expenses = []


def add_expense(description, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    expenses.append({"description": description, "amount": amount})


def show_expenses():
    for expense in expenses:
        print(f"- {expense['description']}: ${expense['amount']:.2f}")

def calculate_total():
    return sum(expense["amount"] for expense in expenses)


if __name__ == "__main__":
    add_expense("Coffee", 10)
    add_expense("Lunch", 12)
    show_expenses()
    #print(f"- Total: ${calculate_total():.2f}")
