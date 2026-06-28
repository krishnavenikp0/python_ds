
"""
class list:
    def append(self,object) # add object to end of the list
    def insert(self,index,element) # add elements at a specified index
    def pop(self,index) # remove the element in the specified index. if index not specified,last element will be removed by default.
    def remove(self,element) # remove first occurance of element.
    def index(self,element) # returns index position of first occurance of the elements
    def count(self,elements) # returns number of occurance of the element
    def reverse(self) # reverse the list
    def sort(self,reverse = False) # sort the list in accending order. reverse = True to sort in decending order
    
"""

orders = ["tea","coffee","juice","tea","dosa","juice"]

# orders.append("friedrice")
# print(orders)

# orders.insert(2,"idly")
# print(orders)

# orders.pop(2)
# print(orders)

# orders.remove("tea")
# print(orders)

# position = orders.index("juice")
# print(position)

# print(orders.count("tea"))
# print(orders.count("teas"))

# orders.reverse()
# print(orders)

# orders.sort()
# print(orders)

orders.sort(reverse=True)
print(orders)
