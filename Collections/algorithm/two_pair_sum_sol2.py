
arr = [2,3,4,5]

target = 8

for num in arr:

    difference = target - num
    
    if difference in arr and difference != num:
        print(f"({num},{difference})")
        break

"""
takes each element from the array.
find the difference of target and element
checks if the difference is in the array or not. if true then difference and the element is a pair

"""