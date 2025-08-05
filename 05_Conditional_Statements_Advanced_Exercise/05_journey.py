budget = float(input())
season = input()
vacation_place = ""
cost = 0
accommodation = ""

if season == "summer":
    if budget <= 100:
        vacation_place = "Bulgaria"
        cost = budget * 0.3
        accommodation = "Camp"
    elif budget <= 1000:
        vacation_place = "Balkans"
        cost = budget * 0.4
        accommodation = "Camp"
    elif budget > 1000:
        vacation_place = "Europe"
        cost = budget * 0.9
        accommodation = "Hotel"
elif season == "winter":
    if budget <= 100:
        vacation_place = "Bulgaria"
        cost = budget * 0.7
        accommodation = "Hotel"
    elif budget <= 1000:
        vacation_place = "Balkans"
        cost = budget * 0.8
        accommodation = "Hotel"
    elif budget > 1000:
        vacation_place = "Europe"
        cost = budget * 0.9
        accommodation = "Hotel"

print (f"Somewhere in {vacation_place}")
print (f"{accommodation} - {cost:.2f}")



