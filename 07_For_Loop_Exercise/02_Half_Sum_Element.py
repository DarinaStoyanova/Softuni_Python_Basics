n = int(input())
new_number = 0
sum_numbers = 0
biggest_number = 0

for _ in range (n):
    new_number = int(input())
    sum_numbers += new_number
    if new_number > biggest_number:
        biggest_number = new_number
sum_without_biggest = sum_numbers - biggest_number
no = abs(biggest_number - sum_without_biggest)

if biggest_number == sum_without_biggest:
    print ("Yes")
    print (f"Sum = {sum_without_biggest}")
elif biggest_number != sum_without_biggest:
    print ("No")
    print(f"Diff = {no}")




