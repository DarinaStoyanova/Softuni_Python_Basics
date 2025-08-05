judges_count = int(input())
average_score = 0
total_score = 0
score_count = 0
command = input() # finish или името на през
while command != "Finish":
    presentation_name = command
    current_score = 0
    for _ in range (judges_count): # _ номер 1 съдия, номер 2 съдия и тн
        score = float (input()) # всяка оценка от всеки съдия
        score_count += 1
        current_score += score # всички оценки от съдиите

    average_score = current_score / judges_count
    print(f"{presentation_name} - {average_score:.2f}.")
    total_score += current_score

    command = input()

if command == "Finish":
    final_score = total_score / score_count
    print (f"Student's final assessment is {final_score:.2f}.")

