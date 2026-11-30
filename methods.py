''' Methods - defined inside a class, it shows the behaviour 
    Types - a)Instance methods - defined with self parameter, can access instance attributes and class attributes
            b)Class methods - defined with cls parameter, can access class attributes only
            c)Static methods - defined with @staticmethod decorator, cannot access instance or class attributes
            '''

# a) Instance methods
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def display(self):
        print(self.name, self.balance)


a1 = BankAccount("Catherine", 1000)

a1.deposit(500)
a1.display()

# b) class methods
class Student:

    college = "MVIT"

    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college


Student.change_college("ABC College")

print(Student.college)

# c) Static methods
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b

print(Calculator.add(10, 20))
print(Calculator.multiply(5, 4))

# Example : all three methods
class Employee:

    company = "Google"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Instance method
    def display(self):
        print(self.name, self.salary)

    # Class method
    @classmethod
    def change_company(cls, company):
        cls.company = company

    # Static method
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0

e1 = Employee("Catherine", 50000)

e1.display()

Employee.change_company("Microsoft")

print(Employee.company)

print(Employee.is_valid_salary(50000))

'''Exercise 1: Instance methods
Create a class Mobile with:
- brand
- price
Methods:
- display_details()
- change_price(new_price)
Create two objects and change the price of only one.'''

class Mobile:
    def __init__(self):
        self.brand = "Samsung"
        self.price = 5,00,000
    def display_details(self):
        print(self.brand)
        print(self.price)
    def change_price(self,new_price):
        self.price = new_price

s = Mobile()
s.display_details()
s.change_price(400000)

'''Exercise 2: Class methods

Create a class Student with:
Class attribute:
college = "MVIT"

Methods:
- Instance method → display_student()
- Class method → change_college()
Change the college name and display it for two different students.'''

class Student:
    college = "MVIT"
    def __init__(self,name,department):
        self.name = name
        self.department = department
    def display_student(self):
        print(self.name)
        print(self.department)
        
    @classmethod
    def change_college(cls,college):
        cls.college = college
        print(cls.college)

s1 = Student("Arnav","AIML")
s1.display_student()
s1.change_college("SMVMCH")

s2 = Student("Rohit","CSE")
s2.display_student()
s2.change_college("SMVEC")

'''
Exercise 3: Static methods
Calculator
Create a class with static methods:
- add(a, b)
- subtract(a, b)
- multiply(a, b)
- is_even(number)
Don't use self or cls in these methods.
'''
class Calculator:
    @staticmethod
    def add(a,b):
        print(a+b)
    @staticmethod
    def subtract(a,b):
        print(a-b)
    @staticmethod
    def multiply(a,b):
        print(a*b)
    @staticmethod
    def is_even(number):
        if (number % 2 == 0):
            return True
        else:
            return False
        
'''
Exercise 4: Employee Management

Create an Employee class with:

Attributes:
- name
- salary
- Class attribute company
Methods:
- display() – instance method
- increase_salary(percent) – instance method
- change_company(name) – class method
- is_valid_salary(salary) – static method returning True if salary is greater than zero

'''
class Employee:
    company = "ZOHO"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display(self):
        print(self.name)
        print(self.salary)
    def inc_salary(self,bonus):
        self.salary +=bonus
        print("Updated salary:" ,self.salary)
    @classmethod
    def change_company(cls,company):
        cls.company = company
        print(cls.company)
    @staticmethod
    def is_valid_salary(salary):
        if salary > 0:
            return True
        else:
            return False
e1 = Employee("lisa",20000)
e1.display()
e1.inc_salary(300)
e1.change_company("Infosys")
e1.is_valid_salary(e1.salary)
