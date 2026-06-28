"""

Salary Breakdown
An employee has:

 Basic salary = ₹25,000
 HRA = 20% of basic
 Bonus = ₹5,000
 Tax = 10% on total salary (basic + HRA + bonus)

Task: Find the final in-hand salary.

"""
basic_salary = 25000
HRA = 20
bonus = 5000

HRA_amt = basic_salary * (20 / 100)

total_salary = basic_salary + HRA_amt + bonus

tax = 10
tax_amt = total_salary * (10 / 100)

final_salary = total_salary - tax_amt
print("The final in hand salary:", final_salary)
