
"""
Create a parent class Employee with employee ID, name, and salary. 
Create a child class Manager with department details. Display all details and calculate the annual salary.

"""

class Employee:

    def __init__(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = salary

class Manager(Employee):

    def __init__(self, name, id, salary,department):
        super().__init__(name, id, salary)
        self.department = department

    def display(self):

        print(self.name,self.id,self.salary,self.department)

    