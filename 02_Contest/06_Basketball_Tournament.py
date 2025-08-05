match_count = 0
points_dessy_team = 0
points_other_team = 0
dessy_win_count = 0
dessy_loss_count = 0
cur_match_count = 0

command = input()
while command != "End of tournaments":
    match_counts = int(input())
    for match in range (1, match_counts + 1):
        match_count += 1
        cur_match_count += 1
        points_dessy_team = int(input())
        points_other_team = int(input())
        if points_dessy_team > points_other_team:
            dessy_win_count += 1
            difference_des = points_dessy_team - points_other_team
            print(f"Game {cur_match_count} of tournament {command}: win with {difference_des} points.")
        elif points_dessy_team < points_other_team:
            dessy_loss_count += 1
            difference_tm = points_other_team - points_dessy_team
            print(f"Game {cur_match_count} of tournament {command}: lost with {difference_tm} points.")

    command = input()
    cur_match_count = 0

if command == "End of tournaments":
    percent_wins = (dessy_win_count / match_count) * 100
    print (f"{percent_wins:.2f}% matches win")
    percent_loss = (dessy_loss_count / match_count) * 100
    print (f"{percent_loss:.2f}% matches lost")







