
"""
Length of Words
Find the length of each word using list comprehension.

words = ["python", "java", "html", "css"]

"""
words = ["python", "java", "html", "css"]

length_of_word = {w:len(w) for w in words}
print("words = ",length_of_word)
