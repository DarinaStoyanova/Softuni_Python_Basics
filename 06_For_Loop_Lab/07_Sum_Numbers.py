n = int(input())
number = 0
sum_numbers = 0
for _ in range (n):
    number = int(input())
    if number != 0:
        sum_numbers += number
print(sum_numbers)

# Втори начин:

n = int(input())
number = 0
sum_numbers = 0
for _ in range (n):
    number = int(input())
    sum_numbers += number
print(sum_numbers)