"""
Simple Interest Calculation
A person invests ₹10,000 for 3 years at an interest rate of 8% per year.

Task:

 Calculate simple interest
 Find total amount after 3 years

"""
principle_amt = 10000
interest_rate = 8
time = 3

simple_interest = (principle_amt * interest_rate * time) / 100
print("The simple interest for 3 years: ",simple_interest)

total_amt = principle_amt + simple_interest
print("The total amount after 3 years: ",total_amt)

