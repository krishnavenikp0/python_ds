

wgt_in_kg = int(input(" enter your weight in kg : "))
hgt_in_cm = int(input(" enter your height in cm : "))

hgt_in_mtr = hgt_in_cm / 100

bmi = wgt_in_kg / (hgt_in_mtr**2)

bmi = round(bmi) # round function used to round up the decimal values. bmi = round(bmi,2) -2 indicats the number of decimal points.

print(bmi)

if bmi < 19:
    print("Underweight")

elif bmi in range(19,25):
    print("Normal weight")

elif bmi in range(25,30):
    print("Over weight")

else:
    print("Obese")