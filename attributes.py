''' There are three types of varaiables 
1. instance attributes

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Catherine", 20)
s2 = Student("John", 21)

2. class attributes

class Student:

    college = "MVIT"

s1 = Student()
print(s1.college)

class attributes can be rewritten 

class Student:
    college = "MVIT"
s1 = Student()
s1.college = "sans&V"
print(s1.college)

class attributes can be updated 

class Student:
    college = "MVIT"
s1 = student()
Student.college = "UPVSM"
print(s1.college)

while using mutable attributes use them inside a constructor so that each object has its own values

 '''

'''example 1:
Create a Car class with a 
class attribute wheels = 4 and 
instance attributes brand and colour. 
Create three objects and display their details.
'''

class Car:
    wheels = 4
    def __init__(self,brand,colour):
        self.brand = brand
        self.colour = colour

car1 = Car("Ferrari","blue")
car2 = Car("lambo","cherry red")
car3 = Car("Porsche","pink")

print(car1.brand,car1.colour,car1.wheels)
print(car2.brand,car2.colour,car2.wheels)
print(car3.brand,car3.colour,car3.wheels)

'''example 2:
Create a Student class with 
class attribute college = "MVIT" and 
instance attributes name and department.'''

class Student:
    college = "MVIT"
    def __init__(self,name,department):
        self.name = name
        self.department = department
obj = Student("Arnav","AIML")
print(obj.name,obj.department,obj.college)

'''example 3:
Create an Employee class with:
- Class attribute company = "Infosys"
- Instance attributes name and salary
Create three employees. 
Change the company name using the class name and display all employees details.'''

class Employee:
    company = "Infosys"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

employee1 = Employee("Barbara",20000)
employee2 = Employee("Shawn",30000)
employee3 = Employee("Mendelev",60000)

Employee.company = "Deloitte"

print(employee1.name,employee1.salary,employee1.company)
print(employee2.name,employee2.salary,employee2.company)
print(employee3.name,employee3.salary,employee3.company)

'''example 4:
Create a BankAccount class with a 
class attribute bank_name and 
instance attributes holder_name and balance. 
Change the bank name and observe the output.
'''

class BankAccount:
    bank_name = "SBI"
    def __init__(self,holder_name,balance):
        self.holder_name = holder_name
        self.balance = balance

BankAccount.bank_name = "Indian bank"
obj = BankAccount("astha",50000000)
print(obj.holder_name,obj.balance,obj.bank_name)