n = int(input())
new_number1 = 0
new_number2 = 0
current_sum = 0
previous_sum_numbers = 0
for _ in range (n):
    new_number1 = int(input())
    new_number2 = int(input())
    current_sum = new_number1 + new_number2
    previous_sum_numbers += current_sum
print (current_sum)
print (previous_sum_numbers)

