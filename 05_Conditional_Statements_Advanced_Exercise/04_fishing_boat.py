# group_budget = int(input())
# season = input()
# fisherman_count = int(input())
# ship_price = 0
# total_ship_price = 0
# result = ""
#
# if season == "Spring":
#     ship_price = 3_000
#     if fisherman_count <= 6:
#         total_ship_price = ship_price * (1 - 0.10)
#     elif 7 <= fisherman_count <= 11:
#         total_ship_price = ship_price * (1 - 0.15)
#     elif fisherman_count >= 12:
#         total_ship_price = ship_price * (1 - 0.25)
# elif season == "Summer":
#     ship_price = 4_200
#     if fisherman_count <= 6:
#         total_ship_price = ship_price * (1 - 0.10)
#     elif 7 <= fisherman_count <= 11:
#         total_ship_price = ship_price * (1 - 0.15)
#     elif fisherman_count >= 12:
#         total_ship_price = ship_price * (1 - 0.25)
# elif season == "Autumn":
#     ship_price = 4_200
#     if fisherman_count <= 6:
#         total_ship_price = ship_price * (1 - 0.10)
#     elif 7 <= fisherman_count <= 11:
#         total_ship_price = ship_price * (1 - 0.15)
#     elif fisherman_count >= 12:
#         total_ship_price = ship_price * (1 - 0.25)
# elif season == "Winter":
#     ship_price = 2_600
#     if fisherman_count <= 6:
#         total_ship_price = ship_price * (1 - 0.10)
#     elif 7 <= fisherman_count <= 11:
#         total_ship_price = ship_price * (1 - 0.15)
#     elif fisherman_count >= 12:
#         total_ship_price = ship_price * (1 - 0.25)
#
# if fisherman_count % 2 == 0 and not season == "Autumn":
#     total_ship_price = total_ship_price * (1 - 0.05)
#
# if group_budget >= total_ship_price:
#     money_left = group_budget - total_ship_price
#     result = f"Yes! You have {money_left:.2f} leva left."
# elif total_ship_price > group_budget:
#     money_needed = total_ship_price - group_budget
#     result = f"Not enough money! You need {money_needed:.2f} leva."
# print (result)

group_budget = int(input())
season = input()
fisherman_count = int(input())
ship_price = 0
total_ship_price = 0
result = ""

if season == "Spring":
    ship_price = 3_000
    if fisherman_count <= 6:
        total_ship_price = ship_price * (1 - 0.10)
    elif 7 <= fisherman_count <= 11:
        total_ship_price = ship_price * (1 - 0.15)
    elif fisherman_count >= 12:
        total_ship_price = ship_price * (1 - 0.25)
elif season == "Summer" or season == "Autumn":
    ship_price = 4_200
    if fisherman_count <= 6:
        total_ship_price = ship_price * (1 - 0.10)
    elif 7 <= fisherman_count <= 11:
        total_ship_price = ship_price * (1 - 0.15)
    elif fisherman_count >= 12:
        total_ship_price = ship_price * (1 - 0.25)
elif season == "Winter":
    ship_price = 2_600
    if fisherman_count <= 6:
        total_ship_price = ship_price * (1 - 0.10)
    elif 7 <= fisherman_count <= 11:
        total_ship_price = ship_price * (1 - 0.15)
    elif fisherman_count >= 12:
        total_ship_price = ship_price * (1 - 0.25)

if fisherman_count % 2 == 0 and not season == "Autumn":
    total_ship_price = total_ship_price * (1 - 0.05)

if group_budget >= total_ship_price:
    money_left = group_budget - total_ship_price
    result = f"Yes! You have {money_left:.2f} leva left."
elif total_ship_price > group_budget:
    money_needed = total_ship_price - group_budget
    result = f"Not enough money! You need {money_needed:.2f} leva."
print (result)
