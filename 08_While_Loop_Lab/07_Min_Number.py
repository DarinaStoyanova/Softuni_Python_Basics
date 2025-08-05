import sys
min_number = sys.maxsize

while True:
    text_or_number = input()
    if text_or_number != "Stop":
        text_or_number = int(text_or_number)
        if text_or_number < min_number:
            min_number = text_or_number
    elif text_or_number == "Stop":
        break
print (f"{min_number}")