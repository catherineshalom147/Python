''' Encapsultion - it means hiding the data and methods within a class
    Types - a) Public members - can be accessed from anywhere
            b) Private members - can be accessed only within the class
            c) Protected members - can be accessed within the class and its subclasses
            '''
# Public (can be accessed from anywhere)

class BankAccount:
    def __init__(self,salary):
        self.salary = salary
    def display(self):
        print("Salary:",self.salary)
obj = BankAccount(22000) 
obj.display()

# Private - uses self._ (intended to use within the class only)

class BankAccount:
    def __init__(self,salary):
        self._salary = salary
    def deposit(self,amount):
        self._salary += amount
    def withdraw(self,amount):
        if amount < self._salary:        
            self._salary -= amount
        else:
            print("Insufficient balance")
    def display(self):
        print("Salary:",self._salary)
obj = BankAccount(200000)
obj.deposit(2000)
obj.withdraw(3000)
obj.display()   

# Private types - get,set

class BankAccount:
    def __init__(self,salary):
        self.__salary = salary
    def get_salary(self):
        return self.__salary
    def set_salary(self,salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary")
obj = BankAccount(20000)    
print(obj.get_salary())
obj.set_salary(30000)
print(obj.get_salary())

# Protected - uses self._ ( intended to use within the classes and subclasses)
class Parent:
    def __init__(self):
        self._name = "Arnav"

class Child(Parent):
    def display(self):
        print(self._name)

s1 = Child()
s1.display()