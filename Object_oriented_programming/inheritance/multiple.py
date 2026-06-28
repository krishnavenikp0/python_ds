

class Mother:

    def dance(self):
        print("Mother dancing skill")

class Father:
    
    def coding(self):
        print("Father coding skill")

class Child(Mother,Father):

    def sleeping(self):
        print("Child sleeping skill")

child_instance = Child()
child_instance.sleeping()
child_instance.dance()
child_instance.coding()
