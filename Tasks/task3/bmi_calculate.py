"""
Write a program to check BMI category:
<18.5 → Underweight
18.5-24.9 → Normal
25-29.9 → Overweight
≥30 → Obese

"""
wgt_in_kg = int(input(" enter your weight in kg : "))
hgt_in_cm = int(input(" enter your height in cm : "))

hgt_in_mtr = hgt_in_cm / 100

bmi = wgt_in_kg / (hgt_in_mtr**2)

bmi = round(bmi) 

print(bmi)

if bmi < 19:
    print("Underweight")

elif bmi in range(19,25):
    print("Normal")

elif bmi in range(25,30):
    print("Overweight")

else:
    print("Obese")
