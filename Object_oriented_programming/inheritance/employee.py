

class Employee:

    def __init__(self,name,id,department):
        self.name = name
        self.id = id
        self.department = department

    def display(self):
        print(self.name,self.id,self.department)

class Developer(Employee):

    def __init__(self, name, id, department,language,framework):
        super().__init__(name, id, department)
        self.language = language
        self.framework = framework

    def display_developer(self):
        print(self.language,self.framework)

developer_instance = Developer("manu",212,"developer","python","django")
developer_instance.display()
developer_instance.display_developer()