n = int(input())
previous_number = 0

while True:
    next_number = previous_number * 2 + 1
    previous_number = next_number
    if previous_number <= n:
        print(previous_number)
    else:
        break
