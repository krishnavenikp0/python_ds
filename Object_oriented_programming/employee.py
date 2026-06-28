
class Employee:

    name:str

    designation:str

    salary:int

    gender:str


    def set_employee(self,name,designation,salary,gender):

        self.name = name

        self.designation = designation

        self.salary = salary

        self.gender = gender

    def display_employee(self):

        print(self.name,self.designation,self.salary,self.gender)



emp1 = Employee()

emp2 = Employee()

emp1.set_employee("Amal","qa",56000,"male")

emp2.set_employee("Deeba","analyst",56000,"female")

emp1.display_employee()
emp2.display_employee()