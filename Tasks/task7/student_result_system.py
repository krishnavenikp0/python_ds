
"""
Student Result System
   - Enter marks for 5 subjects.
   - Calculate total and average.
   - Display grade based on average.

"""
sub1 = int(input("Enter mark of subject 1 : "))
sub2 = int(input("Enter mark of subject 2 : "))
sub3 = int(input("Enter mark of subject 3 : "))
sub4 = int(input("Enter mark of subject 4 : "))
sub5 = int(input("Enter mark of subject 5 : "))

total = sub1 + sub2 + sub3 + sub4 + sub5

avg = total / 5

print("Your Average mark is : ",avg)

if avg >= 90:
    print("Your Grade is A+")

elif avg >= 80:
    print("Your Grade is A")

elif avg >= 70:
    print("Your Grade is B+")

elif avg >= 60:
    print("Your Grade is B")

elif avg >= 50:
    print("Your Grade is C+")

elif avg >= 40:
    print("Your Grade is C")

elif avg < 40:
    print("Fail !")
