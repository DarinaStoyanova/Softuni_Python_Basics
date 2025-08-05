number = int(input())

for n in range (1111, 9999+1): # 1111, 1112, 1113 ... 9999
    n_as_string = str(n) # '1111', '1112' ....

    special = True
    for digit in n_as_string:
        if int(digit) == 0 or number % int(digit) != 0:
            special = False
            break
    if special:
        print (n, end=" ")
