
arr = [5,3,7,9,2,1,8,4,6]

target = 10

for num in arr:
    diff = target - num
    if diff in arr and diff != num:
        print(f"({diff},{num})")
