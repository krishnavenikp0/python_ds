"""
Create a function to calculate and return bmi

"""

def calculate_bmi(hgt_in_cm , wgt_in_kg):

    hgt_in_mtr = hgt_in_cm / 100

    bmi = wgt_in_kg / (hgt_in_mtr ** 2)

    return bmi

print(calculate_bmi(164,65))
