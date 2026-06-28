
def add(*args): # *args will accept any number of parameters as tuple, because the parameters should not be updated.

    print(sum(args))

add(10)
add(10,20)
add(10,20,30)