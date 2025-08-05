days_count = int(input())
total_food = float(input()) # Общо количество храна
current_day = 0
biscuits = 0
food_eaten_by_dog = 0
food_eaten_by_cat = 0

for _ in range (1, days_count+1):
    current_day += 1
    current_food_eaten_by_dog = int(input())
    food_eaten_by_dog += current_food_eaten_by_dog
    current_food_eaten_by_cat = int(input())
    food_eaten_by_cat += current_food_eaten_by_cat
    if food_eaten_by_cat > total_food or food_eaten_by_dog > total_food:
        break
    total_food_eaten = food_eaten_by_cat + food_eaten_by_dog
    if current_day == 3 or current_day == 6 or current_day == 9 or current_day == 12 or current_day == 15 or current_day == 18 or current_day == 21 or current_day == 24 or current_day == 27 or current_day == 30:
        current_biscuits = 0.1 * (current_food_eaten_by_cat + current_food_eaten_by_dog)
        biscuits += current_biscuits


print(f"Total eaten biscuits: {round(biscuits)}gr.")
percent_eaten_food = (total_food_eaten/ total_food) * 100
print(f"{percent_eaten_food:.2f}% of the food has been eaten.")
percent_food_eaten_by_dog = (food_eaten_by_dog / total_food_eaten) * 100
print(f"{percent_food_eaten_by_dog:.2f}% eaten from the dog.")
percent_food_eaten_by_cat = (food_eaten_by_cat / total_food_eaten) * 100
print(f"{percent_food_eaten_by_cat:.2f}% eaten from the cat.")
