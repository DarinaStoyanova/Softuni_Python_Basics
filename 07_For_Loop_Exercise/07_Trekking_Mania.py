groups_count = int(input())
musala = 0
monblan = 0
kilimandjaro = 0
k = 0
everest = 0

for _ in range (groups_count):
    people_count_in_the_gr = int(input())
    if people_count_in_the_gr <= 5:
        musala += people_count_in_the_gr
    elif 6 <= people_count_in_the_gr <= 12:
        monblan += people_count_in_the_gr
    elif 13 <= people_count_in_the_gr <= 25:
        kilimandjaro += people_count_in_the_gr
    elif 26 <= people_count_in_the_gr <= 40:
        k += people_count_in_the_gr
    elif 41 <= people_count_in_the_gr:
        everest += people_count_in_the_gr

total_people = musala + monblan + kilimandjaro + k + everest
musala_perc = musala / total_people * 100
monblan_perc = monblan / total_people * 100
kilimandjaro_perc = kilimandjaro / total_people * 100
k_perc = k / total_people * 100
everest_perc = everest / total_people * 100

print (f"{musala_perc:.2f}%")
print (f"{monblan_perc:.2f}%")
print (f"{kilimandjaro_perc:.2f}%")
print (f"{k_perc:.2f}%")
print (f"{everest_perc:.2f}%")
