total_steps = 0

while True:
    command = input ()
    if command != "Going home":
        command = int(command)
        total_steps += command
        if total_steps >= 10000:
            diff = total_steps - 10000
            print("Goal reached! Good job!")
            print (f"{diff} steps over the goal!")
            break
    elif command == "Going home":
        command = int(input())
        total_steps += command
        if total_steps >= 10000:
            diff = total_steps - 10000
            print("Goal reached! Good job!")
            print (f"{diff} steps over the goal!")
            break
        elif total_steps < 10000:
            diff_no = 10000 - total_steps
            print (f"{diff_no} more steps to reach goal.")
            break
