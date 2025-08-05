total_tickets = 0
student_tickets = 0
kid_tickets = 0
standard_tickets = 0

command = input()
while command != "Finish":
    current_student_tickets = 0
    current_standard_tickets = 0
    current_kid_tickets =  0
    movie_name = command
    total_seats = int(input())
    seats_left = total_seats
    ticket_type = input()
    while ticket_type != "End":
        if ticket_type == "student":
            current_student_tickets += 1
            student_tickets += 1
            seats_left -= 1
            if seats_left == 0:
                break
        elif ticket_type == "standard":
            current_standard_tickets += 1
            standard_tickets += 1
            seats_left -= 1
            if seats_left == 0:
                break
        elif ticket_type == "kid":
            current_kid_tickets += 1
            kid_tickets += 1
            seats_left -= 1
            if seats_left == 0:
                break
        ticket_type = input()
    if ticket_type == "End" or seats_left == 0:
        total_tickets_for_movie = current_kid_tickets + current_student_tickets + current_standard_tickets
        total_tickets += total_tickets_for_movie
        percent_full_cinema = (total_tickets_for_movie / total_seats) * 100
        print(f"{movie_name} - {percent_full_cinema:.2f}% full.")

    command = input()


if command == "Finish":
    print(f"Total tickets: {total_tickets}")
    per_total_student_tickets = (student_tickets / total_tickets) * 100
    per_total_standard_tickets = (standard_tickets / total_tickets) * 100
    per_total_kid_tickets = (kid_tickets / total_tickets) * 100
    print(f"{per_total_student_tickets:.2f}% student tickets.")
    print(f"{per_total_standard_tickets:.2f}% standard tickets.")
    print(f"{per_total_kid_tickets:.2f}% kids tickets.")
