# Първоначално от конзолата се прочита броя на козунаците – цяло число в интервала [1... 100]
# След това за всеки козунак се прочита:
# • Името на пекаря, който е направил козунака – текст
# • До получаване на командата "Stop" се прочита
# o оценка за козунак от един човек – цяло число в интервала [1... 10]

total_score = 0
max_points = 0

kozunaci_count = int(input())
for kozunak in range (1, kozunaci_count + 1):
    chef_name = input()
    command = input() # оценка от всеки човек
    while command != "Stop":
        score = int(command) # оценка от всеки човек
        total_score += score

        command = input()
    if command == "Stop":
        print (f"{chef_name} has {total_score} points.")
        if total_score > max_points:
            max_points = total_score
            max_points_name = chef_name
            print (f"{chef_name} is the new number 1!")

        total_score = 0


print (f"{max_points_name} won competition with {max_points} points!")



# След получаване на командата "Stop" се печата един ред:
# • "{името на пекаря} has {общият брой получени точки} points."
# Ако след командата "Stop", пекарят е с най-много точки до момента, да се отпечата допълнителен ред:
# • "{името на пекаря} is the new number 1!"
# След дегустация на всички козунаци, да се отпечата един ред:
# • "{името на пекаря с най-много точки} won competition with {точките на пекаря} points!"


