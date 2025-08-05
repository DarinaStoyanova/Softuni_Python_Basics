n = int(input()) # Lily's age
washer_price = float(input())
price_per_toy = int (input())
toys = 0
money = 0

for age in range (1, n+1):
    if age % 2 != 0:
        toys += 1
    elif age % 2 == 0:
        money += (age * 5) - 1
money_from_toys = toys * price_per_toy
total_lily_s_money = (money_from_toys + money)
rest = total_lily_s_money - washer_price
money_needed = washer_price - total_lily_s_money
if total_lily_s_money >= washer_price:
    print (f"Yes! {rest:.2f}")
elif total_lily_s_money < washer_price:
    print (f"No! {money_needed:.2f}")

    n = int(input())  # Lily's age
    washer_price = float(input())
    price_per_toy = int(input())
    toys = 0
    money = 0
    current_money_gift = 10

    for age in range(1, n + 1):
        if age % 2 != 0:
            toys += 1
        elif age % 2 == 0:
            current_money_gift += 10 - 1
            money += current_money_gift
    money_from_toys = toys * price_per_toy
    total_lily_s_money = (money_from_toys + money)
    rest = total_lily_s_money - washer_price
    money_needed = washer_price - total_lily_s_money
    if total_lily_s_money >= washer_price:
        print(f"Yes! {rest:.2f}")
    elif total_lily_s_money < washer_price:
        print(f"No! {money_needed:.2f}")


# n = int(input()) # Lily's age
# washer_price = float(input())
# price_per_toy = int (input())
# toys = 0
# money = 0
# current_money_gift = 10

# for age in range (1, n+1):
#     if age % 2 != 0:
#         toys += 1
#     elif age % 2 == 0:
#         current_money_gift += 10 - 1
#         money += current_money_gift
# money_from_toys = toys * price_per_toy
# total_lily_s_money = (money_from_toys + money)
# rest = total_lily_s_money - washer_price
# money_needed = washer_price - total_lily_s_money
# if total_lily_s_money >= washer_price:
#     print (f"Yes! {rest:.2f}")
# elif total_lily_s_money < washer_price:
#     print (f"No! {money_needed:.2f}")