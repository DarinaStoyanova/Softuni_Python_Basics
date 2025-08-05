sum_not_prime = 0
sum_prime = 0

command = input()
while command != "stop":
    number = int(command)
    if number < 0:
        print ("Number is negative.")
        command = input()
        continue
    is_prime = True
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        sum_prime += number
    else:
        sum_not_prime += number

    command = input()

print(f"Sum of all prime numbers is: {sum_prime}")
print(f"Sum of all non prime numbers is: {sum_not_prime}")