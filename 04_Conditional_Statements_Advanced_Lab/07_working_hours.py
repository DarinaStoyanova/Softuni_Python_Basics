# Да се напише програма, която чете час от денонощието(цяло число) и ден от седмицата(текст)
# - въведени от потребителя
# и проверява дали офисът на фирма е отворен, като работното време на офисът е от 10-18 часа,
# от понеделник до събота включително

time = int(input())
day_of_the_week = input()
result = ""

if (10 <= time and time <= 18) and (day_of_the_week == "Monday"
        or day_of_the_week == "Tuesday"
        or day_of_the_week == "Wednesday"
        or day_of_the_week == "Thursday"
        or day_of_the_week == "Friday"
        or day_of_the_week == "Saturday"):
    result = "open"
else:
    result = "closed"
print (result)
