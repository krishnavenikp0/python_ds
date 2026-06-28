
arr = [5,3,7,9,2,1,8,4,6]

target = 15

arr.sort()
print(arr)

left = 0
right = len(arr)-1

while left < right:
    sum = arr[left] + arr[right]
    
    if sum == target:
        print(f"({arr[left]},{arr[right]})")

        left += 1
        right -= 1

    elif sum < target:
        left += 1

    elif sum > target:
        right -= 1

