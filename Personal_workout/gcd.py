
n1 = int(input("Enter number 1 : "))
n2 = int(input("Enter number 2 : "))
n3 = int(input("Enter number 3 : "))

smallest_num = min(n1,n2,n3)

for i in range(1,smallest_num+1):
    if(n1 % i == 0 and n2 % i == 0 and n3 % i == 0):
        gcd = i

print(gcd)
