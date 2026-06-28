
numbers = [10,11,12,7,8,9,10,11,15,16]

# display mean

total = 0
for num in numbers:
    total += num
mean = total / len(numbers)
print("Mean : ",mean)


# display median

numbers.sort()
print(numbers)
length = len(numbers)
if length % 2 != 0:
    mid = length // 2
    median = numbers[mid]
else:
    mid1_index = length // 2
    mid1 = numbers[mid1_index]
    mid2_index = mid1_index + 1
    mid2 = numbers[mid2_index]
    median = (mid1 + mid2) / 2

print("Median : ",median)

#mid = length // 2
#print("Median : ",numbers[mid])

# display mode

max_frequent_count = numbers.count(numbers[0])
max_frequent_number = numbers[0]

for num in numbers:
    if numbers.count(num) > max_frequent_count:
        max_frequent_count = numbers.count(num)
        max_frequent_number = num

print("Mode : ",max_frequent_number)
