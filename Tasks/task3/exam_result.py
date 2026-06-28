"""
Write a program to check exam result:
If any subject mark < 40 → Fail
If all ≥ 40 and average ≥ 75 → Distinction
If average ≥ 60 → First Class
Else → Pass

"""
sub1 = int(input("enter mark of subject 1 : "))
sub2 = int(input("enter mark of subject 2 : "))
sub3 = int(input("enter mark of subject 3 : "))
sub4 = int(input("enter mark of subject 4 : "))
sub5 = int(input("enter mark of subject 5 : "))

avg = (sub1 + sub2 + sub3 + sub4 + sub5)/5

if sub1 < 40 or sub2 < 40 or sub3 < 40 or sub4 < 40 or sub5 < 40:
    print("Fail...!")

elif sub1 >= 40 and sub2 >= 40 and sub3 >= 40 and sub4 >= 40 and sub5 >= 40 and avg >= 75:
    print("Distinction")

elif avg >= 60:
    print("First class")

else:
    print("Pass")