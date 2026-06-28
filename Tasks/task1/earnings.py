"""
Time and Work Earnings
A worker earns ₹500 per day. He worked:

 20 full days
 5 half days

Task: Calculate total earnings.

"""
wage = 500

full_day = 20
full_day_wage = full_day * wage

half_day = 5
half_day_wage = half_day * (wage / 2)

total_earning = full_day_wage + half_day_wage
print("Total earning: ", total_earning)
