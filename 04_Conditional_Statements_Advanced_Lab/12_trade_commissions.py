city = input()
sales = float(input())
commission = 0
is_error = False
if 0 <= sales <= 500 and city == "Sofia":
    commission = sales * 0.05
elif 500 < sales <= 1000 and city == "Sofia":
    commission = sales * 0.07
elif 1000 < sales <= 10000 and city == "Sofia":
    commission = sales * 0.08
elif sales > 10000 and city == "Sofia":
    commission = sales * 0.12
elif 0 <= sales <= 500 and city == "Varna":
    commission = sales * 0.045
elif 500 < sales <= 1000 and city == "Varna":
    commission = sales * 0.075
elif 1000 < sales <= 10000 and city == "Varna":
    commission = sales * 0.1
elif sales > 10000 and city == "Varna":
    commission = sales * 0.13
elif 0 <= sales <= 500 and city == "Plovdiv":
    commission = sales * 0.055
elif 500 < sales <= 1000 and city == "Plovdiv":
    commission = sales * 0.08
elif 1000 < sales <= 10000 and city == "Plovdiv":
    commission = sales * 0.12
elif sales > 10000 and city == "Plovdiv":
    commission = sales * 0.145
else :
    is_error = True
if is_error:
    print("error")
else:
    print (f"{commission:.2f}")

