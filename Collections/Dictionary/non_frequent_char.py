
text = "PYTHONPROGRAMMINGISSIMPLE"

char = {}

for ch in text:
    if ch in char:
        char[ch] += 1
    else:
        char[ch] = 1


for k,v in char.items():
    if v == 1:
        print(k)

