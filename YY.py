""" Create student class that takes name & marks of 3 subjects as 
arguments in constructor. Then create a method to print the average"""
class Student:
    def __init__(self, name, marks):
        self.name = name 
        self.marks = marks

    def avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("average of marks is",sum/3)

S1 = Student("Pawan",[23,45,67])
S1.avg()