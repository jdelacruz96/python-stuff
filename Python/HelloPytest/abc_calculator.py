#To make testing smoother, I can use an interface
#An interface in python is just an abstract class with only method signatures
#To create an abstract class, I need to import some specific things

#Python keeps all its abstract class/method things inside this abc package (abstract class)
#So we're going to import what we need.
from abc import ABC, abstractmethod

#Notice, creating an abstract class doesn't use some abstract keyword 
#We create a class and have it inherit from ABC
class CalculatorAbc(ABC):
    
    #Annotation from abc pacakage that denotes this method is abstract
    #Same abstract method rules as Java
    @abstractmethod
    def addition(self, num1, num2):
        pass

    @abstractmethod
    def subtraction(self, num1, num2):
        pass


