flowers_type = input()
flowers_count = int(input())
budget = int(input())
roses_price = 5.00
dahlias_price = 3.80
tulips_price = 2.80
narcissus_price = 3.00
gladiolus_price = 2.50
result = ""
money_needed = 0.00
money_left = 0.00

if flowers_type == "Roses" and flowers_count > 80:
    total_price = roses_price * flowers_count
    final_price = total_price * (1 - 0.10)
elif flowers_type == "Roses" and flowers_count <= 80:
    final_price = roses_price * flowers_count
elif flowers_type == "Dahlias" and flowers_count > 90:
    total_price = dahlias_price * flowers_count
    final_price = total_price * (1 - 0.15)
elif flowers_type == "Dahlias" and flowers_count <= 90:
    final_price = dahlias_price * flowers_count
elif flowers_type == "Tulips" and flowers_count > 80:
    total_price = tulips_price * flowers_count
    final_price = total_price * (1 - 0.15)
elif flowers_type == "Tulips" and flowers_count <= 80:
    final_price = tulips_price * flowers_count
elif flowers_type == "Narcissus" and flowers_count < 120:
    total_price = narcissus_price * flowers_count
    final_price = total_price * (1 + 0.15)
elif flowers_type == "Narcissus" and flowers_count >= 120:
    final_price = narcissus_price * flowers_count
elif flowers_type == "Gladiolus" and flowers_count < 80:
    total_price = gladiolus_price * flowers_count
    final_price = total_price * (1 + 0.20)
elif flowers_type == "Gladiolus" and flowers_count >= 80:
    final_price = gladiolus_price * flowers_count

if final_price > budget:
    money_needed = final_price - budget
    result = f"Not enough money, you need {money_needed:.2f} leva more."
elif final_price <= budget:
    money_left = budget - final_price
    result = f"Hey, you have a great garden with {flowers_count} {flowers_type} and {money_left:.2f} leva left."
print(result)