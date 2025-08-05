minutes_control = int(input())
seconds_control = int(input())
len_of_the_terrain = float(input())
sec_for_100_meters = int(input())
# Трябва да се има предвид, че поради наклона на улея, на всеки 120 метра неговото време намаля с 2.5 секунди.

min_to_sec_contr = minutes_control * 60 + seconds_control
times_reduce_time = len_of_the_terrain / 120 # колко пъти ще му намалее времето
total_terrain = len_of_the_terrain / 100 # колко пъти ще измине 100 метра
total_1 = total_terrain * sec_for_100_meters # колко време, за да измине терена без намаляването
total = total_1 - (times_reduce_time * 2.5)

if total <= min_to_sec_contr:
    print("Marin Bangiev won an Olympic quota!")
    print(f"His time is {total:.3f}.")
elif total > min_to_sec_contr:
    time_needed = total - min_to_sec_contr
    print(f"No, Marin failed! He was {time_needed:.3f} second slower.")



# • Ако времето на Марин е по-малко или равно на контролата:
#
# • Ако времето на Марин е повече от това на контролата:
# o "No, Marin failed! He was {недостигащи секунди} second slower." Резултатът трябва да е форматиран до третия знак след десетичния знак.
# Примерен вход и изход
#  Marin Bangiev won an Olympic quota!"
#  o "His time is {времето на Марин в секунди}."