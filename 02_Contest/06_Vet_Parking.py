# За всеки четен ден и
# нечетен час, паркингът таксува 2.50 лева. Във всеки нечетен ден и четен час таксата е 1.25 лева,
# във всички останали случаи се заплаща 1 лев. Таксуването става на всеки изминал час от деня.
# Всеки един от изходите трябва да бъде закръглен до втория знак след десетичната запетая.

# Брой дни – цяло число в интервала [1 … 5]
# • Брой часове за всеки един от дните - цяло число в интервала [1 … 24]

price_per_hour = 0
hour_count = 0
counter_days = 0
total_price = 0

days_count = int(input())
hours = int(input())
for day in range (1, days_count+1):
    counter_days += 1
    for hour in range (1, hours + 1):
        if day % 2 == 0 and hour % 2 != 0:
            price_per_hour += 2.50
        elif day % 2 != 0 and hour % 2 == 0:
            price_per_hour += 1.25
        else:
            price_per_hour += 1
    print (f"Day: {counter_days} - {price_per_hour:.2f} leva")
    total_price += price_per_hour
    price_per_hour = 0

print (f"Total: {total_price:.2f} leva")


# За всеки изминал ден, общата сума, която трябва да се плати:
# "Day: {индексът на деня} - {общата сума за деня} leva"
# • Когато програмата приключи:
# "Total: {общата сума за всички дни} leva"

