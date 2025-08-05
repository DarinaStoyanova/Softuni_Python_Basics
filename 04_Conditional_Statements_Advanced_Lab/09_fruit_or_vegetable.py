item = input()
result = ""
if (item == "banana"
        or item == "apple"
        or item == "kiwi"
        or item == "cherry"
        or item == "lemon"
        or item == "grapes"):
    result = "fruit"
elif (item == "tomato"
        or item == "cucumber"
        or item == "pepper"
        or item == "carrot"):
    result = "vegetable"
else:
    result = "unknown"
print (result)
