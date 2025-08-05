money_needed_for_vacation = float(input())
starting_money = float(input())
total_money = starting_money
days = 0
spend_days = 0



command = input() # save, spend
while command == "save" or command == "spend":
    money_for_save_or_spend = float(input())
    if command == "save":
        spend_days = 0
        total_money += money_for_save_or_spend
        days += 1
    elif command == "spend":
        total_money -= money_for_save_or_spend
        days += 1
        spend_days += 1
        if total_money < 0:
            total_money = 0
    if spend_days == 5:
        print ("You can't save the money.")
        print (f"{days}")
        break
    if total_money >= money_needed_for_vacation:
        print(f"You saved the money for {days} days.")
        break

    command = input()