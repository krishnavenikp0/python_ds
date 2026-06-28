

class Calculator:

    def add(self,num1,num2):

        return num1 + num2
    
    def add(self,num1,num2,num3):

        return num1 + num2 + num3
    
    def add(self,num1,num2,num3,num4): # since python using interpriter, this will be the method that will be stored.

        return num1 + num2 + num3 + num4
    
total = Calculator()
total.add(10,15)     # this will return error
total.add(10,20,30)  # this will return error
total.add(10,20,30,40)
