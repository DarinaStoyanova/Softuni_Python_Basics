desired_height = int(input())
start_height = desired_height - 30
jump_count_negative = 0
jump_count = 0

while True:
    command = int(input())  # колко см е скочил
    jump_count += 1
    if command > start_height:
        start_height += 5
        jump_count_negative = 0
        if command > desired_height:
            print(f"Tihomir succeeded, he jumped over {desired_height}cm after {jump_count} jumps.")
            break
    elif command <= start_height:
        jump_count_negative += 1
        if jump_count_negative == 3:
            print(f"Tihomir failed at {start_height}cm after {jump_count} jumps.")
            break


