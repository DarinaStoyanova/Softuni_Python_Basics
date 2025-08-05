# Брои на клиентите в магазина – цяло число [1... 100]
# • След това за всеки един клиент на нов ред до получаване на командата "Finish" се чете:
# o Покупката която клиента е избрал–текст("basket","wreath"или"chocolate bunny")
bought_item_count = 0
total = 0
cur_total = 0

customer_count = int(input())
for customer in range (1, customer_count+1):
    command = input()
    while command != "Finish":
        bought_item = command
        if bought_item == "basket":
            bought_item_count += 1
            cur_total += 1.50
        elif bought_item == "wreath":
            bought_item_count += 1
            cur_total += 3.80
        elif bought_item == "chocolate bunny":
            bought_item_count += 1
            cur_total += 7
        command = input()

    if command == "Finish":
        if bought_item_count % 2 == 0:
            cur_total = cur_total * (1 - 0.20)
        print (f"You purchased {bought_item_count} items for {cur_total:.2f} leva.")
        total += cur_total
        bought_item_count = 0
        cur_total = 0
average_spending = total / customer_count
print (f"Average bill per client is: {average_spending:.2f} leva.")

# При получаване на командата "Finish" да се отпечата един ред:
# o "You purchased {броя на покупките} items for {крайната цена} leva."
# • Накрая, след като всички клиенти приключат с покупките, да се отпечата на един ред
# o "Averagebillperclientis:{средноаритметичнонапаритекоитое
# похарчил всеки един клиент} leva."