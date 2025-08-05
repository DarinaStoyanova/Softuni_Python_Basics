searched_book = input()
book_count = 0

while True:
    book_taken = input()
    if book_taken != searched_book and book_taken != "No More Books":
        book_count += 1
    elif book_taken == "No More Books":
        print("The book you search is not here!")
        print(f"You checked {book_count} books.")
        break
    elif book_taken == searched_book:
        print(f"You checked {book_count} books and found it.")
        break
