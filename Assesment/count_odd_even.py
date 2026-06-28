"""
Display count of odd and even numbers from 1 to n

"""

n = int(input("Enter a number : "))

odd_count = 0
even_count = 0

for num in range(1,n+1):

    if num % 2 == 0:
        even_count += 1 # same as even_count = even_count + 1

    else:
        odd_count +=1

print("Odd count : ",odd_count)
print("even count : ",even_count)