
arr = [2,3,4,5,6]

arr.sort()

target = 8

left = 0
right = len(arr)-1

while left < right:
    cur_sum = arr[left] + arr[right]
    if cur_sum == target:
        print(f"({arr[left]},{arr[right]})")

        left += 1
        right -= 1

    elif cur_sum < target:
        left += 1

    elif cur_sum > target:
        right -= 1

