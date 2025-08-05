total_eggs_1 = int(input())
total_eggs_2 = int(input())

command = input()
while command != "End":
    if command == "one":
        total_eggs_2 -= 1
    elif command == "two":
        total_eggs_1 -= 1
    if total_eggs_1 == 0 or total_eggs_2 == 0:
        break

    command = input()

if total_eggs_1 == 0:
    print(f"Player one is out of eggs. Player two has {total_eggs_2} eggs left.")
elif total_eggs_2 == 0:
    print (f"Player two is out of eggs. Player one has {total_eggs_1} eggs left.")
elif command == "End":
    print(f"Player one has {total_eggs_1} eggs left.")
    print(f"Player two has {total_eggs_2} eggs left.")
