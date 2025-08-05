stadium_capacity = int(input())
fans_count = int(input())
a = 0
b = 0
v = 0
g = 0

for fan in range (fans_count):
    sector = input()
    if sector == "A":
        a += 1
    elif sector == "B":
        b += 1
    elif sector == "V":
        v += 1
    elif sector == "G":
        g += 1

percent_fans_a = (a / fans_count) * 100
percent_fans_b = (b / fans_count) * 100
percent_fans_v = (v / fans_count) * 100
percent_fans_g = (g / fans_count) * 100
# както и общият процент на феновете за двата отбора, спрямо капацитета на стадиона.
percent_total_fans = (fans_count / stadium_capacity) * 100

print(f"{percent_fans_a:.2f}%")
print(f"{percent_fans_b:.2f}%")
print(f"{percent_fans_v:.2f}%")
print(f"{percent_fans_g:.2f}%")
print(f"{percent_total_fans:.2f}%")