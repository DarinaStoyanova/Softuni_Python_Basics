while True:
    destination = input()
    if destination == "End":
        break
    budget = float(input())
    money = 0
    while True:
        new_money = float(input())
        money += new_money
        if budget <= money:
            print (f"Going to {destination}!")
            break




