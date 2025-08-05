total_budget = float(input()) # бюджетът с който стартират
nights_count = int(input())
price_per_night = float(input())
percent_additional_expenses = int(input())

# Трябва да се има предвид, че ако броят на нощувките е по-голям от 7, цената за нощувка се намаля с 5%.
if nights_count > 7:
    discount = price_per_night * 0.05
    price_per_night = price_per_night - discount

nights_expenses = nights_count * price_per_night
additional_expenses = total_budget * (percent_additional_expenses/100)
total_expenses = nights_expenses + additional_expenses

if total_expenses <= total_budget:
    money_left = total_budget - total_expenses
    print(f"Ivanovi will be left with {money_left:.2f} leva after vacation.")
else:
    money_needed = total_expenses - total_budget
    print(f"{money_needed:.2f} leva needed.")


