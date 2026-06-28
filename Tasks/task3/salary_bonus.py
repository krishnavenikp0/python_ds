
"""
Write a program to calculate salary with bonus:
If salary < 20000 → 20% bonus
20000-50000 → 10% bonus
>50000 → 5% bonus

"""

salary = int(input("enter your salary : "))

if salary < 20000:

    salary = salary + (salary * 20)/100
    print("Your salary with bonus is :",salary)

elif salary in range(20000,50001):

    salary = salary + (salary * 10)/100
    print("Your salary with bonus is :",salary)

elif salary > 50000:

    salary = salary + (salary * 5)/100
    print("Your salary with bonus is :",salary)

else:
    print("No bonus")


      
