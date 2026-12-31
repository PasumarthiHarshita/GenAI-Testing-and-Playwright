"""
Inheritance: Inheritance is a fundamental concept in object-oriented programming (OOP) that allows a class (called the child or subclass) to inherit attributes and methods from another class (called the parent or superclass). This promotes code reusability and establishes a hierarchical relationship between classes.
In Python, inheritance is implemented by defining a new class that specifies the parent class in parentheses.
"""
class Parent:
    def __init__(self, name):
        self.name = name
    def greet(self):
        print(f"Hello, my name is {self.name}.")

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Call the constructor of the parent class
        self.age = age
    def introduce(self):
        print(f"I am {self.age} years old.")

# Create an instance of the Child class
child_instance = Child("Alice", 10)
child_instance.greet()  # Call the inherited method
child_instance.introduce()  # Call the method specific to the child class