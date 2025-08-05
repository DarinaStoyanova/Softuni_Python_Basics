projection_type = input()
rows = int(input())
columns = int(input())
ticket_price = 0.0

if projection_type == "Premiere":
    ticket_price = 12.00
elif projection_type == "Normal":
    ticket_price = 7.50
elif projection_type == "Discount":
    ticket_price = 5.00

ticket_gain = ticket_price * (rows * columns)
print (f"{ticket_gain} leva")