shape = input()
if shape == "square":
    size_a = float(input())
    area = size_a * size_a
    print(f"{area:.3f}")
if shape == "rectangle":
    size_a = float(input())
    size_b = float(input())
    area = size_a * size_b
    print(f"{area:.3f}")
if shape == "circle":
    from math import pi
    radius = float(input())
    area = pi * radius * radius
    print(f"{area:.3f}")
if shape == "triangle":
    size = float(input())
    height = float(input())
    area = (size * height) / 2
    print(f"{area:.3f}")