coins = 0
change = float(input())

while True:
    if change >= 2:
        change -= 2
        change = round(change,2)
        coins += 1
        continue
    if change >= 1:
        change -= 1
        change = round(change,2)
        coins += 1
        continue
    if change >= 0.50:
        change -= 0.50
        change = round(change,2)
        coins += 1
        continue
    if change >= 0.20:
        change -= 0.20
        change = round(change,2)
        coins += 1
        continue
    if change >= 0.10:
        change -= 0.10
        change = round(change,2)
        coins += 1
        continue
    if change >= 0.05:
        change -= 0.05
        change = round(change,2)
        coins += 1
        continue
    if change >= 0.02:
        change -= 0.02
        change = round(change,2)
        coins += 1
        continue
    if change >= 0.01:
        change -= 0.01
        change = round(change,2)
        coins += 1
        continue
    if change == 0:
        break

print (coins)

