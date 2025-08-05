# Брой отворени табове в браузъра n - цяло число в интервала [1...10]
#
# · Заплата - число в интервала [500...1500]
#
# След това n – на брой пъти се чете име на уебсайт – текст

n = int(input()) # брой отворени табове
salary = float(input())

for _ in range (n):
    txt = input()
    if txt == "Facebook":
        salary -= 150
        if salary < 0:
            break
    elif txt == "Instagram":
        salary -= 100
        if salary < 0:
            break
    elif txt == "Reddit":
        salary -= 50
        if salary < 0:
            break

if salary <= 0:
    print("You have lost your salary.")
else:
    print (f"{int(salary)}")

