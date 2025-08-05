annual_tax = int(input())

sneakers = annual_tax * (1 - 0.40)
clothes = sneakers * (1 - 0.20)
ball = 1/4 * clothes
accessories = 1/5 * ball

total_cost = sneakers + clothes + ball + accessories + annual_tax
print(f"{total_cost:.2f}")
