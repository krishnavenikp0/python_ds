
"""
class dict:
    
    def keys(self) # return all keys
    def values(self) # return all values
    def items(self) # return all key value pair
    def get(key) # returns the value of the key

"""

roman = {
    "I":1,
    "V":5,
    "X":10,
    "L":50}

roman["C"] = 100
roman["D"] = 500
roman["M"] = 1000

print("Keys =>")
for k in roman.keys():
    print(k)


print("Values =>")
for v in roman.values():
    print(v)


print("Key Value =>")
for k,v in roman.items():
    print(k,v)
