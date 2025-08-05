cake_width = int(input())
cake_height = int(input())
cake_size = cake_width * cake_height
count_pieces = 0
rest_pieces = 0

command = input () # count pieces
while command != "STOP":
    count_pieces = int(command)
    cake_size = cake_size - count_pieces
    if cake_size > 0:
        command = input()
        continue
    elif cake_size <= 0:
        rest_pieces = abs(cake_size)
        print(f"No more cake left! You need {rest_pieces} pieces more.")
        break

if command == "STOP":
    print (f"{cake_size} pieces are left.")





