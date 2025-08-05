upper_limit_first_num = int(input()) # 3
upper_limit_second_num = int(input()) # 5
upper_limit_third_num = int(input()) # 5
# Първата и третата цифра трябва да бъдат четни.
# Втората цифра трябва да бъде просто число в диапазона [2...7].


for first_num in range (2, upper_limit_first_num + 1, 2):
    for third_num in range(2, upper_limit_third_num + 1, 2):


            is_prime = True
            for second_num in range (2, upper_limit_second_num + 1): # 2,3,4,5,
                if second_num % 2 == 0 and second_num != 2:
                    is_prime = False
                    continue

                print(f"{first_num}{second_num}{third_num}")