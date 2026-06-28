"""
Loan Calculation (Basic EMI Approximation)
Loan amount = ₹50,000
Interest rate = 10% per year
Time = 2 years

Task:

 Calculate total interest
 Calculate total amount to be paid
 Calculate approximate monthly payment

"""
loan_amt = 50000
int_rate = 10
time = 2

interest = (loan_amt * int_rate * time) / 100
print("Total interest: ",interest)

total_amt = loan_amt + interest
print("Total amount to be paid: ", total_amt)

monthly_payment = total_amt / 24
# time is 2 yrs = 24 months

print("Approximate monthly payment: ", monthly_payment)
