actors_name = input()
points_academy = float(input())
n = int(input()) # брой оценяващи
current_points = points_academy

for _ in range (n):
    name_of_exam_person = input()
    len(name_of_exam_person)
    points = float(input())
    current_points += (len(name_of_exam_person) * points) / 2
    if current_points > 1250.5:
        print (f"Congratulations, {actors_name} got a nominee for leading role with {current_points:.1f}!")
        break

else:
    points_needed = 1250.5 - current_points
    print (f"Sorry, {actors_name} you need {points_needed:.1f} more!")
