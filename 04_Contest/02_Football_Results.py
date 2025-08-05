# Резултат от първия мач – текст
# 2. Резултат от втория мач – текст
# 3. Резултат от третия мач – текст

result_first = input() # "2:0"
result_second = input() # "2:0"
result_third = input() # "2:0"
team_won = 0
team_lost = 0
team_drown = 0

if result_first[0] > result_first[2]:
    team_won += 1
elif result_first[0] < result_first[2]:
    team_lost += 1
elif result_first[0] == result_first[2]:
    team_drown += 1
if result_second[0] > result_second[2]:
    team_won += 1
elif result_second[0] < result_second[2]:
    team_lost += 1
elif result_second[0] == result_second[2]:
    team_drown += 1
if result_third[0] > result_third[2]:
    team_won += 1
elif result_third[0] < result_third[2]:
    team_lost += 1
elif result_third[0] == result_third[2]:
    team_drown += 1


print(f"Team won {team_won} games.")
print(f"Team lost {team_lost} games.")
print(f"Drawn games: {team_drown}")

# "Team won {брой спечелени мачове} games."
# • "Team lost {брой загубени мачове} games."
# • "Drawn games: {брой равни мачове}"
