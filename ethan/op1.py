


class Employee:
    def __init__(self, fulname,position,status,age):
        self.fulname = fulname
        self.position = position
        self.status = status
        self.age = age
    def work(self):
        print(self.fulname,"is working")

Employee1 = Employee("Ken Mwenda", "Md", "Married", 55)

print(Employee1.fulname,Employee1.status,Employee1.position)
Employee1.work()

Employee2 = Employee("Jean Kamau", "program manager", "Single", 34)
Employee3 = Employee("Mark Joe", "Lecturer", "Married", 25)





