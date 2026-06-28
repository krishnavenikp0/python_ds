""""
text = " hello! word123 python "

"""
def alphanumeric_count(text):

    alpha_count = 0
    digit_count = 0

    for ch in text:

        if ch.isalpha():
            alpha_count += 1

        elif ch.isdigit():
            digit_count += 1

    print(alpha_count)
    print(digit_count)

alphanumeric_count(" hello! word123 python ")
