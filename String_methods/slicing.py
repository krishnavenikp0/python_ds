"""
Slicing : extracting a portion from a sequence [string, list]

syntax:

sequence[start : stop : step]

"""

text = "python programming"
#       123456789012345678

# portion = text[7 : 14]
# print(portion)

# print(text[: 6])# if start is not mentioned the slicing start from 0.

# print(text[7 :])# if stop is not mentioned the slicing stops in the last.

# print(text[:])# if start and stop is not mentioned the the whole text will be printed.

reverse_string = text[::-1]
print(reverse_string)
