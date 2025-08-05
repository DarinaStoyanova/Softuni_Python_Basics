bad_score_count = int(input()) # брой незадоволит оценки, които може да пол
times_bad_score = 0
task_count = 0
score = 0
new_score = 0
last_task_name = ""
while True:
    name_of_the_task = input()
    if name_of_the_task != "Enough":
        score = int(input())
        new_score += score
        task_count += 1
        last_task_name = name_of_the_task
        if score <= 4:
            times_bad_score += 1
            if times_bad_score == bad_score_count:
                print (f"You need a break, {times_bad_score} poor grades.")
                break
    elif name_of_the_task == "Enough":
        average_score = new_score / task_count
        print (f"Average score: {average_score:.2f}")
        print (f"Number of problems: {task_count}")
        print (f"Last problem: {last_task_name}")
        break


