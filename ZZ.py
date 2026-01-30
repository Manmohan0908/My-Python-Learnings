class Employee:
    role = "security"
    department = "IT"
    salary = 5000

    @classmethod
    def showdetails(cls):
        print(cls.department,cls.role,cls.salary)

class Engineer(Employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age

e1= Engineer("pawan",32)
print(e1.showdetails())