name_of_the_student = input()
student_class = 1
max_tries = 0
average_grade = 0

while True:
    students_grade = float(input())
    if students_grade >= 4:
        student_class += 1
        average_grade += students_grade / 12
        if student_class == 13:
            print(f"{name_of_the_student} graduated. Average grade: {average_grade:.2f}")
            break
    elif students_grade < 4:
        student_class += 0
        max_tries += 1
        if max_tries == 2:
            print(f"{name_of_the_student} has been excluded at {student_class} grade")
            break



