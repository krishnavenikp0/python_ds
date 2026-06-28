

def is_palindrome(word):

    reverse_word = word[::-1]

    return word == reverse_word

print(is_palindrome("madam"))
print(is_palindrome("put"))