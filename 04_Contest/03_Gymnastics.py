# Първи ред – държава – текст ("Russia", "Bulgaria" или "Italy")
# • Втори ред – уред - текст ("ribbon", "hoop" или "rope")

country = input()
ured = input()
ribbon_count = 0

if country == "Russia":
    if ured == "ribbon":
        difficulty = 9.100
        performance = 9.400
    elif ured == "hoop":
        difficulty = 9.300
        performance = 9.800
    elif ured == "rope":
        difficulty = 9.600
        performance = 9.000
elif country == "Bulgaria":
    if ured == "ribbon":
        difficulty = 9.600
        performance = 9.400
    elif ured == "hoop":
        difficulty = 9.550
        performance = 9.750
    elif ured == "rope":
        difficulty = 9.500
        performance = 9.400
elif country == "Italy":
    if ured == "ribbon":
        difficulty = 9.200
        performance = 9.500
    elif ured == "hoop":
        difficulty = 9.450
        performance = 9.350
    elif ured == "rope":
        difficulty = 9.700
        performance = 9.150

total = difficulty + performance
needed = 20 - total
needed_points_percent = (needed/20) * 100
print(f"The team of {country} get {total:.3f} on {ured}.")
print(f"{needed_points_percent:.2f}%")

