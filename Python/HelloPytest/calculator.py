#The implementation of my calculator
from abc_calculator import CalculatorAbc
import numbers

class Calculator(CalculatorAbc): 
    
    #Some basic arithmetic math methods.
    def addition(self, num1:int , num2:int):
        #We added type hints above, to help other devs know what out method expects
        #If we want to enforce these further, we can actually check the argument types 
        #Before we continue
        if isinstance(num1, numbers.Number) and isinstance(num2, numbers.Number):
            #If our arguments are both numbers, then we do our addition. 
            result = num1 + num2
            return result
        else:
            raise Exception("One or more arguments were not numbers!")
        
    def subtraction(self, num1:int , num2:int):
        #We added type hints above, to help other devs know what out method expects
        #If we want to enforce these further, we can actually check the argument types 
        #Before we continue
        if isinstance(num1, numbers.Number) and isinstance(num2, numbers.Number):
            #If our arguments are both numbers, then we do our addition. 
            result = num1 - num2
            return result
        else:
            raise Exception("One or more arguments were not numbers!")