# Inheritance - It is the process of inheriting the methods and objects of one class into another class
# Example:
class School:
    def id (self):
        print("Every student has unique id")
class Student(School):
    def name(self,n):
        print('name: ',n)
obj = Student()
obj.id()
obj.name("allen")

''' Types of inheritance 
    1. Single level Inheritance - one child class inherits from parent class'''

class Company:
    def aim(self):
        print("TO BE COMPETATIVE")
class Employee(Company):
    def goal(self):
        print(" TO REACH THE TARGET")
obj = Employee()
obj.aim()
obj.goal()

# 2. Multiple Inheritance - one child class inherits from one or more parent class
class Cat:
    def cat_Nature(self):
        print("Cats are selfish")
class Dog:
    def dog_Nature(self):
        print("dogs are loyal")
class Animal(Cat,Dog):
    def Nature(self):
        print("All animals have 5 senses")
obj = Animal()
obj.cat_Nature()
obj.dog_Nature()

#3. Multilevel Inheritance - a child class inherits from a parent class and then another child class inherits from that child class 
class Bank:
    def Account(self):
        print("Every bank has unique account number")
class Employee(Bank):
    def Employee_status(self):
        print("every employee works for the bank")
class Customer(Employee):
    def Customer_status(self):
        print("every customer approaches the bank through the employee")
obj = Customer()
obj.Account()
obj.Employee_status()
obj.Customer_status()

#4.Hierachical Inheritance - multiple child class inherits a single parent class
class Family:
    def nature(self):
        print("A family contains similar gene")
class Father(Family):
    def nature_father(self):
        print("rough and tough")
class Mother(Family):
    def nature_mother(self):
        print("soft and kind")
class Child(Family):
    def nature_child(self):
        print("childish and innocent")
f = Father()
m = Mother()
c = Child()

# 5. Hybrid Inheritance - combination of two more types of inheritances
class Person:
    def display_person(self):
        print("Person details")

class Student(Person):
    def study(self):
        print("Student is studying")

class Employee(Person):
    def work(self):
        print("Employee is working")

class TeachingAssistant(Student, Employee):
    def assist(self):
        print("Teaching assistant helps students")

t = TeachingAssistant()

t.display_person()
t.study()
t.work()
t.assist()