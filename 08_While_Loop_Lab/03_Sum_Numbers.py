main_number = int(input())
new_number_sum = 0
new_number = 0

while True:
    new_number = int(input())
    new_number_sum += new_number
    if new_number_sum >= main_number:
        break

print (f"{new_number_sum}")
