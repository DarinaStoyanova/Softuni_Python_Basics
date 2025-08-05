n = int(input())
new_number = 0
left_side = 0
right_side = 0
for inx in range (2 * n): # 0,1,2,3
    new_number = int(input())
    if inx < n:
        left_side += new_number
    else:
        right_side += new_number
if right_side == left_side:
    print(f"Yes, sum = {left_side}")
elif right_side != left_side:
    diff = abs(right_side - left_side)
    print (f"No, diff = {diff}")