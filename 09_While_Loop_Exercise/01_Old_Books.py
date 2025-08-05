searched_book = input()
book_count = 0
command = input()
while command != searched_book:
    if command != "No More Books":
        book_count += 1
    elif command == "No More Books":
        print ("The book you search is not here!")
        print (f"You checked {book_count} books.")
        break
    command = input()

if command == searched_book:
    print (f"You checked {book_count} books and found it.")

