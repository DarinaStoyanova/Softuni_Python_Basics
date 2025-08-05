strawberries_price = float(input())
bananas_kg = float(input())
oranges_kg = float(input())
raspberries_kg = float(input())
strawberries_kg = float(input())


price_raspberries = strawberries_price / 2
price_oranges = price_raspberries * (1 - 0.40)
price_bananas = price_raspberries * (1 - 0.80)

money_needed = (strawberries_price * strawberries_kg) + (price_bananas * bananas_kg) + (price_oranges * oranges_kg) + (price_raspberries * raspberries_kg)

print(f"{money_needed:.2f}")