class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    # This was missing and caused most of your 'Failed' tests
    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        return True

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def __str__(self):
        title = f"{self.name:*^30}\n"
        items = ""
        for item in self.ledger:
            desc = item["description"][:23].ljust(23)
            amt = f"{item['amount']:>7.2f}"
            items += f"{desc}{amt}\n"
        total = f"Total: {self.get_balance()}"
        return title + items + total


def create_spend_chart(categories):
    spent_amounts = []
    for category in categories:
        spent = sum(abs(item['amount']) for item in category.ledger if item['amount'] < 0)
        spent_amounts.append(spent)
    
    total_spent = sum(spent_amounts)
    # Handle division by zero if no spending has occurred
    if total_spent == 0:
        percentages = [0] * len(categories)
    else:
        percentages = [(s / total_spent * 100) // 10 * 10 for s in spent_amounts]

    res = "Percentage spent by category\n"
    for i in range(100, -1, -10):
        res += f"{str(i).rjust(3)}| "
        for p in percentages:
            res += "o  " if p >= i else "   "
        res += "\n"

    res += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    names = [cat.name for cat in categories]
    max_len = max(len(name) for name in names)
    
    for i in range(max_len):
        res += "     "
        for name in names:
            if i < len(name):
                res += f"{name[i]}  "
            else:
                res += "   "
        if i < max_len - 1:
            res += "\n"

    return res
