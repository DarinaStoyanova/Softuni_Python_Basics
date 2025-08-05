tournament_count = int(input())
starting_points = int(input())
gained_new_points = 0
gained_tournament = 0
for tournament in range (tournament_count):
    tournament_phase = input()
    if tournament_phase == "W":
        gained_new_points += 2000
        gained_tournament += 1
    elif tournament_phase == "F":
        gained_new_points += 1200
    elif tournament_phase == "SF":
        gained_new_points += 720
total_points = starting_points + gained_new_points
average_points_per_tournament = gained_new_points / tournament_count
# колко процента от всички турнири е спечелил
percent_gained_tournaments = (gained_tournament / tournament_count) * 100

print(f"Final points: {total_points}")
print(f"Average points: {int(average_points_per_tournament)}")
print(f"{percent_gained_tournaments:.2f}%")
