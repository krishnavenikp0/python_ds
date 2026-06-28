

credit_score = int(input("enter your credit score : "))

if credit_score in range(800,851):
    print("Excellent")

elif credit_score in range(740,800):
    print("Very good")

elif credit_score >= 670 and credit_score <= 739:
    print("Good")

elif credit_score >= 580 and credit_score <= 669:
    print("Fair")

elif credit_score >= 300 and credit_score <= 579:
    print("Poor")

else:
    print("Invalid Credit score")
