# · Първият ред съдържа час на изпита - цяло число от 0 до 23;
# · Вторият ред съдържа минута на изпита - цяло число от 0 до 59;
# · Третият ред съдържа час на пристигане - цяло число от 0 до 23;
# · Четвъртият ред съдържа минута на пристигане - цяло число от 0 до 59.
hour_of_the_exam = int(input()) # 0 до 23
minutes_of_the_exam = int(input())# от 0 до 59;
hour_of_arriving = int(input()) # от 0 до 23;
minutes_of_arriving = int(input()) # от 0 до 59
result = ""

total_exam_minutes = hour_of_the_exam * 60 + minutes_of_the_exam
total_arriving_minutes = hour_of_arriving * 60 + minutes_of_arriving

if total_exam_minutes == total_arriving_minutes:
    result = "On time"
elif total_exam_minutes > total_arriving_minutes:
    


# 45 , 40
# if hour_of_the_exam == hour_of_arriving and minutes_of_the_exam == minutes_of_arriving:
#     result = "On time"
# elif hour_of_the_exam == hour_of_arriving and minutes_of_arriving == minutes_of_the_exam - 30:
#     if minutes_of_arriving > 60:
#         hour_of_arriving = hour_of_arriving + 1