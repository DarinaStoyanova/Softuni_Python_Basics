import sys
biggest_number = -sys.maxsize
while True:
    number = input()
    if number != "Stop":
        number = int(number)
        if number > biggest_number:
            biggest_number = number
    elif number == "Stop":
        break
print(f"{biggest_number}")

