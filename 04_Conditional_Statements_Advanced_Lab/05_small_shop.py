product = input()
city = input()
quantity = float(input())
result = 0.0
if product == "coffee" and city == "Sofia":
    result = quantity * 0.50
elif city == "Sofia" and product == "water":
    result = quantity * 0.80
elif city == "Sofia" and product == "beer":
    result = quantity * 1.20
elif city == "Sofia" and product == "sweets":
    result = quantity * 1.45
elif city == "Sofia" and product == "peanuts":
    result = quantity * 1.60
elif city == "Plovdiv" and product == "coffee":
    result = quantity * 0.40
elif city == "Plovdiv" and product == "water":
    result = quantity * 0.70
elif city == "Plovdiv" and product == "beer":
    result = quantity * 1.15
elif city == "Plovdiv" and product == "sweets":
    result = quantity * 1.30
elif city == "Plovdiv" and product == "peanuts":
    result = quantity * 1.50
elif city == "Varna" and product == "coffee":
    result = quantity * 0.45
elif city == "Varna" and product == "water":
    result = quantity * 0.70
elif city == "Varna" and product == "beer":
    result = quantity * 1.10
elif city == "Varna" and product == "sweets":
    result = quantity * 1.35
elif city == "Varna" and product == "peanuts":
    result = quantity * 1.55
print (result)

# !!!!! Втори вариант !!!!
# if city == "Sofia":
#     if product == "coffee":
#         price = 0.50
#     elif product == "water":
#         price = 0.80
# # .........
# total_amount = quantity * price
# print (total_amount)