

char = input("enter a character : ").lower()
#lower() is used to change the upper case to lower case

match char:

    case 'a'|'e'|'i'|'o'|'u': print("VOWEL")

    case _: print("consonant") 