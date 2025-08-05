month = input() #May, June, July, August, September or October
nights = int(input())
room_type = ""
price_per_night_st = 0.0
price_per_night_ap = 0.0
discount_st = 0.0
discount_ap = 0.0

if month == "May" or month == "October":
    room_type = "Studio"
    price_per_night_st = 50
    if nights > 7:
        discount_st = 0.05
    if nights > 14:
        discount_st = 0.3
    room_type = "Apartment"
    price_per_night_ap = 65
    if nights > 14:
        discount_ap = 0.1
elif month == "June" or month == "September":
    room_type = "Studio"
    price_per_night_st = 75.20
    if nights > 14:
        discount_st = 0.2
    room_type = "Apartment"
    price_per_night_ap = 68.70
    if nights > 14:
        discount_ap = 0.1
elif month == "July" or month == "August":
    room_type = "Studio"
    price_per_night_st = 76
    room_type = "Apartment"
    price_per_night_ap = 77
    if nights > 14 and room_type == "Apartment":
        discount_ap = 0.1

total_price_after_discount_ap = nights * price_per_night_ap * (1 - discount_ap)
total_price_after_discount_st = nights * price_per_night_st * (1 - discount_st)
print (f"Apartment: {total_price_after_discount_ap:.2f} lv.")
print (f"Studio: {total_price_after_discount_st:.2f} lv.")