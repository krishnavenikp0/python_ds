"""
ATM Withdrawal System
User has a balance of 10000. Allow withdrawals until balance becomes zero or user exits. Display remaining balance after each transaction.

"""
bal = 10000

while (True):

    amt = int(input("Enter the amount to withdraw : "))

    if bal <= 0:

        print("Insufficient balance")

        break

    bal = bal - amt
    print(f"The remaining balance : {bal}")
