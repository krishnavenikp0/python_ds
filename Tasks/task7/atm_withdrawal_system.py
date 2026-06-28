
"""
ATM Withdrawal System
   - Enter account balance and withdrawal amount.
   - Check if sufficient balance is available.
   - Display updated balance or insufficient balance message.

"""
account_balance = int(input("Enter the account balance : "))
amt = int(input("Enter the amount to withdraw : "))

if amt < account_balance:
    account_balance -= amt
    print(f"Dear customer {amt} Rs debited from your account, Available balance is {account_balance} Rs")
else:
    print("Insufficient balance !")