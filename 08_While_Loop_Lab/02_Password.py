name = input()
password = input()
while True:
    entered_password = input()
    if entered_password != password:
        continue
    elif password == entered_password:
        print (f"Welcome {name}!")
        break





