"""
ATM Balance Checker
Write functions for deposit, withdrawal, and balance checking in an ATM system.

"""
def atm_balance(deposit, withdraw):

    balance = 0
    
    balance += deposit
    print(f"Rs.{deposit} credited to your account. Your current balance is Rs.{balance}")

    if balance == 0:
        print("Insufficient Balance!")

    else:
        balance -= withdraw
    print(f"Rs.{withdraw} debited from your account. Your current balance is Rs.{balance}")

atm_balance(25000, 3000)
