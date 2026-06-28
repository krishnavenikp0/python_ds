"""
Write a program to check character type:
Alphabet → check uppercase or lowercase
Digit → print "Number"
Special character → print "Special Character"

"""

character = input("Enter character :")

if character.isalpha(): #to check is alphabet
    print("Alphabet")

elif character.isdigit(): #to check is digit
    print("Number")

elif not character.isalnum(): #to check whether alphabet or number
    print("Special character")
