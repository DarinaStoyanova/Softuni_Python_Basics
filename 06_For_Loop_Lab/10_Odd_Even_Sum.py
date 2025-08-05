n = int(input())
sum_numbers_even = 0
sum_numbers_odd = 0
for num in range (n): # 0,1,2,3,4,...
    new_number = int(input())
    if num % 2 == 0:
        sum_numbers_even += new_number
    else:
        sum_numbers_odd += new_number

diff = abs(sum_numbers_odd - sum_numbers_even)

if sum_numbers_odd == sum_numbers_even:
    print ("Yes")
    print (f"Sum = {sum_numbers_odd}")
else:
    print ("No")
    print (f"Diff = {diff}")
