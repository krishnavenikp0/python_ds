
trip = {
    "anal":2000,
    "aravind":1800,
    "aswin":2500,
    "jithesh":750}

trip["rohan"] = 500 # add a new key:value pair

trip["anal"] += 1000 # update the value 

trip["aswin"] += 1000

trip["aravind"] -= 500

# for k in trip:
#     print(f"{k} => {trip[k]}")

# total expense

total = 0

for k in trip:

    v = trip[k]
    total += v

print(f"Total expense : {total}")
