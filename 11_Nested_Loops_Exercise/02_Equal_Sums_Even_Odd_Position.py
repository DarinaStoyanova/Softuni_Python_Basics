num_1 = int(input())
num_2 = int(input())

for number in range (num_1, num_2+1):
    number_to_str = str(number)
    sum_numbers_odd_pos = 0
    sum_numbers_even_pos = 0
    for index, digit in enumerate (number_to_str):
        if index % 2 == 0:
            sum_numbers_even_pos += int(digit)
        else:
            sum_numbers_odd_pos += int(digit)
    if sum_numbers_odd_pos == sum_numbers_even_pos:
        print(number_to_str, end= " ")


