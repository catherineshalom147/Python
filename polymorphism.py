'''polymorphism - it is the technique of using a single function in multiple forms
   types -
            1. compile time polymorphism - method overloading
            2. run time polymorphism - method overriding'''
#1. Compile time polymorphism - method overloading (it contains same funciton name but different number of arguments)
class School:
    def student(self,id,name=None,subject=None,major=None):
        print("id: ",id,"name: ",name,"subject: ",subject,"major: ",major)
obj = School()
obj.student(101,"aryan","english")
obj.student(102,"alia")

#2. Run time polymorphism - method overriding (same method name in child and parent class)
class Parent:
    def method1(self):
        print("inside parent class")
class Child(Parent):
    def method1(self):
        print("inside child class")
obj = Child()
obj.method1()