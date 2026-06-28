"""
Simple Interest Calculator
Create a function to calculate simple interest using principal, rate, and time.

"""
def simple_interest(p , r , t):

    simple_interest = (p*r*t)/100

    return simple_interest
print(simple_interest(500,4,2))
print(simple_interest(15750,8,3))
