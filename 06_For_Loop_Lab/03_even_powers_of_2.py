number = int(input()) # 1,2,3
for power in range (0, number + 1, 2):
    print (2 ** power)
# Втори начин:
number = int(input())
for power in range (0,number + 1):
    if power % 2 == 0:
        print (2 ** power)


"""
2ˆ0 = 1
2ˆ1 
2ˆ2 = 4
2ˆ3
2ˆ4 = 16
"""











