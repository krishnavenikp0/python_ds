

#text = "A man, a plan, a canal - panama"

#count = 0

#for ch in text:

    #if ch.isalpha():
        #count += 1

#print(count)

"""
character count in function

"""
def alphabet_count(text):

    count = 0
    for ch in text:

        if ch.isalpha():

            count += 1

    return count

print(alphabet_count("python programming"))
