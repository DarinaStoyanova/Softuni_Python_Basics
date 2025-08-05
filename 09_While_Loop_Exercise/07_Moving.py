space_width = int(input())
space_length = int(input())
space_height = int(input())
total_space = space_width * space_length * space_height
box_count = 0

command = input()
while command != "Done":
    command = int(command)
    box_count += command
    if box_count > total_space:
        square_needed = box_count - total_space
        print(f"No more free space! You need {square_needed} Cubic meters more.")
        break
    command = input()

if command == "Done":
    square_left = total_space - box_count
    print (f"{square_left} Cubic meters left.")

