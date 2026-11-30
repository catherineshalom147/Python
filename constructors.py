''' there are two types of constructors
    1. non parameterised constructor

class details:
    def __init__(self):
        self.name = "unknown"
    
    2. paramterised constructor

class details:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    3. default arguments

class details:
    def __init__(self,name = "unknown", age = 18 ):
        self.name = name
        self.age = age
obj1 = details()
obj = details("lily",28)
print(obj.name,obj.age)
print(obj1.name,obj1.age)
'''

''' example 1:
Create a class Car with a constructor accepting:
- brand
- model
- price
Create two objects and display their details.'''

class Car:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price
obj1 = Car('BMW',"A8",5000000)
obj2 = Car("AUDI","Mx3",900000)

print(obj1.brand,obj1.model,obj1.price)
print(obj2.brand,obj2.model,obj2.price)

'''example 2:
Create an Employee class with:
- name
- employee ID
- salary
Requirements:
- Initialize all attributes using a constructor.
- Create three employee objects.
- Display their details using a method called display().'''

class Employee:
    def __init__(self,name="nil",id=0,salary=0):
        self.name = name
        self.id = id
        self.salary = salary
    def display(self):
        print("Name of the employee:",self.name)
        print("ID of the employee:",self.id)
        print("Salary of the employee:",self.salary)
obj = Employee()
obj1 = Employee("Ali",101,500)
obj2 = Employee("Asha",102,1000)

obj.display()
obj1.display()
obj2.display()

'''exmaple 3:
Create a class BankAccount

Requirements:
- Account holder name
- Account number
- Initial balance
- deposit(amount)
- withdraw(amount)
- display_balance()
Create two accounts and perform different transactions.'''

class BankAccount:
    def __init__(self,acc_name = "unknown",acc_no = 100,balance = 0):
        self.acc_name = acc_name
        self.acc_no = acc_no
        self.balance = balance
    def deposit(self):
        n = int(input("Enter the amount to be deposited:"))
        self.balance += n
    def withdraw(self):
        m = int(input("Enter the amount to withdraw:"))
        if m <= self.balance:
            self.balance -= m
        else:
            print("Insufficient Balance")
    def display(self):
        print("Balance amount:",self.balance)

customer1 = BankAccount("Allen",1020101,5000)
customer2 = BankAccount("Billy",1022513,2000)

customer1.deposit()
customer1.display()

customer2.withdraw()
customer2.display()