import math
price_tenis_raquette = float(input())
tenis_raquette_count = int(input())
sneakers_count = int(input())
price_sneakers = price_tenis_raquette / 6

total_price = (price_tenis_raquette * tenis_raquette_count) + (price_sneakers * sneakers_count)
other_equipment = 0.2 * total_price
total = total_price + other_equipment

price_djokovic = total * 1/8
price_sponsors = total * 7/8

print (f"Price to be paid by Djokovic {math.floor(price_djokovic)}")
print (f"Price to be paid by sponsors {math.ceil(price_sponsors)}")