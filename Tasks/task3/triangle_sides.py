"""
Write a program to classify a triangle based on sides:
All equal → Equilateral
Two equal → Isosceles
All different → Scalene

"""
side_1 = int(input("Enter side 1 : "))
side_2 = int(input("Enter side 2 : "))
side_3 = int(input("Enter side 3 : "))

if side_1 == side_2 and side_1 == side_3 and side_2 == side_3:
    print("The triangle is Equilateral")

elif side_1 == side_2 or side_1 == side_3 or side_2 == side_3:
    print("The triangle is Isosceles")

else:
    print("The triangle is Scalene")

