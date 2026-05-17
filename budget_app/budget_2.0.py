from types import WrapperDescriptorType
from typing import _SpecialForm


class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    # A deposit method that accepts an amount and an optional description.
    # If no description is given, it should default to an empty string.
    # The method should append an object to the ledger list in the form of {'amount': amount, 'description': description}.
    def deposit(self, amount, description=""):
        self.ledger.append({'amount': amount, 'description': description})

    # A withdraw method that accepts an amount and an optional description (default to an empty string).
    # The method should store in ledger the amount passed in as a negative number,
    # and should return True if the withdrawal succeeded and False otherwise.
    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append(
                {'amount': - amount, 'description': description})
            return True
        else:
            return False

    # A get_balance method that returns the current category balance based on ledger.
    def get_balance(self):
        return sum(amnt['amount'] for amnt in self.ledger)

    # A check_funds method that accepts an amount and returns False if it exceeds the balance
    # or True otherwise. This method must be used by both the withdraw and transfer methods.

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True

    # A transfer method that accepts an amount and another Category instance,
    # withdraws the amount with description Transfer to [Destination],
    # deposits it into the other category with description Transfer from [Source],
    # where [Destination] and [Source] should be replaced by the name of destination and source categories.
    # The method should return True when the transfer is successful, and False otherwise.

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True

        else:
            return False

# When a Category object is printed, it should:

# Display a title line of 30 characters with the category name centered between * characters.
# List each ledger entry with up to 23 characters of its description left-aligned and the amount right-aligned (two decimal places, max 7 characters).
# Show a final line Total: [balance], where [balance] should be replaced by the category total.
# Here is an example usage:

    def __str__(self):
        main = f"{self.name:*^30}\n"
        total_sum = sum(total['amount'] for total in self.ledger)
        for title in self.ledger:
            main += f"{title['description'][:23]:23}{title['amount']:>7.2f}\n"
        return f"{main}Total:{total_sum}"


food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
clothing.deposit(240, 'savings')
clothing.withdraw(13.89, 'trenky')


print(food)
print(clothing)
# And here is an example of the output:

# *************Food*************
# initial deposit        1000.00
# groceries               -10.15
# restaurant and more foo -15.89
# Transfer to Clothing    -50.00
# Total: 923.96

# def create_spend_chart(categories):
# 	withdrawals = []
# 	all_withdrawals = 0
# 	spent_by_cat = []
# 	for cat in categories:
# 		for item in cat.ledger:
# 			if item['amount'] < 0:
# 				withdrawals.append(item['amount'])
# 		all_withdrawals = sum(withdrawals)
# 	print(all_withdrawals)


def create_spend_chart(categories):
    spent_by_cat = []

    for cat in categories:
        # 1. Tu si vytvorte premennú (napr. jedna_kategoria = 0)
        category = 0
        # Sem príde váš druhý cyklus, ktorý bude pripočítavať k 'jedna_kategoria'
        for amnt in cat.ledger:
            if amnt['amount'] < 0:
                category += amnt['amount']
        spent_by_cat.append(int(abs(category)))
    print(spent_by_cat)
    all_spent = sum(spent_by_cat)
    print(all_spent)
    percentages = []

    # 2. Po skončení druhého cyklu (ale stále vo vnútri prvého)
    # pridajte výsledok 'jedna_kategoria' do zoznamu spent_by_cat

    # 3. Až úplne na konci (mimo všetkých cyklov) spočítajte celkovú sumu:
    # celkovo = sum(spent_by_cat)

    percentage = "Percentage spent by category\n"
    for i in range(100, -1, -10):
        percentage += f"{i:>3}|\n"
    return percentage


print(create_spend_chart([clothing, food]))
# You should have a function outside the Category class named create_spend_chart(categories)
# that returns a bar-chart string. To build the chart:

# Start with the title Percentage spent by category.
# Calculate percentages from withdrawals only and not from deposits.


# The percentage should be the percentage of the amount spent for each category
# to the total spent for all categories (rounded down to the nearest 10).
# Label the y-axis from 100 down to 0 in steps of 10.
# Use o characters for the bars.
# Include a horizontal line two spaces past the last bar.
# Write category names vertically below the bar.
# This function will be tested with up to four categories.

# Make sure to match the spacing of the example output exactly:

# Percentage spent by category
# 100|
#  90|
#  80|
#  70|
#  60| o
#  50| o
#  40| o
#  30| o
#  20| o  o
#  10| o  o  o
#   0| o  o  o
#     ----------
#      F  C  A
#      o  l  u
#      o  o  t
#      d  t  o
#         h
#         i
#         n
#         g


zoznam = [{'amount': 32, 'description': 'pizza'},
          {'amount': -12, 'description': 'ovocie'}]
zoznam2 = []

# def skuska(amount, descripton=""):
# 	sumy = sum([suma['amount'] for suma in zoznam])
# 	if amount <= sumy:
# 		zoznam2.append({'amount': amount, 'description': descripton })
# 		print(zoznam2)
# 		print(True)
# 		return True
# 	else:
# 		print(zoznam2)
# 		print(False)
# 		return False
# skuska(21, 'jahody')


food = Category('food')
# food.deposit(34, 'pizza')
# # print(food.get_balance())
# food.withdraw(10, 'ovocie')
# # print(food.get_balance())
# clothes = Category('clothes')
# food.transfer(10,clothes)
# # print(clothes.ledger)
# # print(food.get_balance())
# food.transfer(4,clothes)
# print(clothes.ledger)
# print(food.ledger)
# print(food)
