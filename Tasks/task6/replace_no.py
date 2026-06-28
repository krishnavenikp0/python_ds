
"""
Replace Negative Numbers
Replace negative numbers with 0 using list comprehension.

nums = [5, -2, 7, -8, 10, -1]

"""
nums = [5, -2, 7, -8, 10, -1]
nums.sort()

replaced_nums = [0 for n in nums if n < 0]
print("Replaced nums : ",replaced_nums)
