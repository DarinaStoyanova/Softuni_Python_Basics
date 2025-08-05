# На първи ред – бюджетът - реално число в интервала [1.00… 100000.00]
# • След това поредица от два реда (до получаване на команда "Stop" или при заявка за
# купуване на продукт, чиято стойност е по-висока от наличния бюджет) :
# o Име на продукта – текст
# o Цена на продукта – реално число в интервала [1.00… 5000.00]\

budget = float(input())
budget_left = budget
product_count = 0
spending = 0

while True:
    product = input()
    product_price = float(input())
    if product == "Stop" or product_price > budget:
        print(f"You bought {product_count} products for {spending:.2f} leva.")
        break
    if product_price > budget_left:
        money_needed = product_price - budget_left
        print(f"You don't have enough money!")
        print(f"You need {money_needed:.2f} leva!")
        break
    product_count += 1
    if product_count % 3 == 0:
        product_price = product_price / 2
    budget_left -= product_price
    spending += product_price


# • При заявка за покупка на продукт, чиято цена е по-висока от останалите пари, на два реда:
# o "You don't have enough money!"
# o "You need {недостигащи пари} leva!"