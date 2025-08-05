money_or_text = input()
total_money = 0

while True:
    if money_or_text == "NoMoreMoney":
        print(f"Total: {total_money:.2f}")
        break
    elif money_or_text != "NoMoreMoney":
        money_or_text = float(money_or_text)
        if money_or_text < 0:
            print("Invalid operation!")
            print(f"Total: {total_money:.2f}")
            break
        else:
            total_money += money_or_text
            print(f"Increase: {money_or_text:.2f}")
    money_or_text = input()



