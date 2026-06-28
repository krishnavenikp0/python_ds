
"""
comprehension: an easy way to create a new list|tuple|set|dictionary from a sequence

syntax
result = return_value  iteration  condition
list => [return_value  iteration  condition]
tuple => (return_value  iteration  condition)
set => {return_value  iteration  condition}
dictionary => {return_value  iteration  condition}

"""

numbers = [2,4,6,8,10]

squares = [num**2 for num in numbers ]
print(squares)

cubes = [num**3 for num in numbers]
print(cubes)

sum = [num+2 for num in numbers]
print(sum)
