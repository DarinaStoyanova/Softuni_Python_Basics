# На първия ред до получаване на командата "Finish" - име на филма – текст
# • На втори ред – свободните места в салона за всяка прожекция – цяло число [1 ... 100]
# • За всеки филм, се чете по един ред до изчерпване на свободните места в залата или до получаване на
# командата "End":
# o Типаназакупениябилет-текст("student","standard","kid")
student_tickets = 0
standard_tickets = 0
kid_tickets = 0
current_stud_tickets = 0
current_stand_tickets = 0
current_kid_tickets = 0

command = input() # име на филма
while command != "Finish":
    free_seats = int(input())
    current_free_seats = free_seats
    while current_free_seats > 0:
        ticket_type = input()
        if ticket_type == "End":
            break
        if ticket_type == "student":
            student_tickets += 1
            current_stud_tickets += 1
            current_free_seats -= 1
        elif ticket_type == "standard":
            standard_tickets += 1
            current_stand_tickets += 1
            current_free_seats -= 1
        elif ticket_type == "kid":
            kid_tickets += 1
            current_kid_tickets += 1
            current_free_seats -= 1
    bought_tickets = current_stud_tickets + current_kid_tickets + current_stand_tickets
    percent_full = (bought_tickets / free_seats) * 100
    print(f"{command} - {percent_full:.2f}% full.")

    current_stand_tickets = 0
    current_kid_tickets = 0
    current_stud_tickets = 0

    command = input()

if command == "Finish":
    total_tickets = student_tickets + standard_tickets + kid_tickets
    print (f"Total tickets: {total_tickets}")
    student_tickets_percent = (student_tickets / total_tickets) * 100
    print (f"{student_tickets_percent:.2f}% student tickets.")
    standard_tickets_percent = (standard_tickets /total_tickets) * 100
    print (f"{standard_tickets_percent:.2f}% standard tickets.")
    kid_tickets_percent = (kid_tickets / total_tickets) * 100
    print (f"{kid_tickets_percent:.2f}% kids tickets.")
