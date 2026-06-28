
arr = [5,3,7,9,2,1,8,4,6]

target = 12

length = len(arr)-1

for i in range(0,length):
    for j in range(i+1,length+1):
        sum = arr[i] + arr[j]
        if sum == target:
            print(f"({arr[i]},{arr[j]})")
