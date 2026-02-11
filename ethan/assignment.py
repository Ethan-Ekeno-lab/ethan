from os import name

number = int(input("enter a number:"))
if number % 2 == 0:
    print("this",number,"is even")
else:
    print("this",number,"is odd")




# parameters in brackets
def student(name,gender,age):
    print(name,gender,age)

student("ethan","male","18")

def employee(name,position,gender,age):
    print(name,position,gender,age)

employee("Mike","hr","male","34")
