movie_budget = float(input())
destination = input()
season = input()
days_count = int(input())

expenses_per_day = 0
if season == "Winter":
    if destination == "Dubai":
        expenses_per_day = 45000
    elif destination == "Sofia":
        expenses_per_day = 17000
    elif destination == "London":
        expenses_per_day = 24000
elif season== "Summer":
    if destination == "Dubai":
        expenses_per_day = 40000
    elif destination == "Sofia":
        expenses_per_day = 12500
    elif destination == "London":
        expenses_per_day = 20250

total_expenses = expenses_per_day * days_count
total_expenses_after_taxes = total_expenses

if destination == "Dubai":
    total_expenses_after_taxes = total_expenses * (1 - 0.3)
elif destination == "Sofia":
    total_expenses_after_taxes = total_expenses * (1 + 0.25)

if total_expenses_after_taxes <= movie_budget:
    money_left = movie_budget - total_expenses_after_taxes
    print(f"The budget for the movie is enough! We have {money_left:.2f} leva left!")
else:
    money_needed = total_expenses_after_taxes - movie_budget
    print(f"The director needs {money_needed:.2f} leva more!")

