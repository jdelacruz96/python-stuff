#This file will hold my unit tests written with pytest

#Importing my class to be tested and its interface/abstract class
from abc_calculator import CalculatorAbc
from calculator import Calculator

import pytest

calculator = Calculator() #Creating a Calculator type object to gain access to its methods

#After that, we can just write tests

#Just like Java, and JS, tests are just methods/functions
#When we run our test, any functions that start with "test_" will be picked up by pytest
#and run as a test suite
def test_addition_success():
    result = calculator.addition(5,5) #we know this should be 10
    assert result == 10 #asserting that result should now hold 10
    
def test_subtraction_success():
    result = calculator.subtraction(5, 7)
    assert result == -2 

#We can check to see if our funtion raises an exception when someone enters a string arg
#We can use pytest.raises to do so
def test_addition_strings_entered():
    
    #Telling pytest that the code inside the next block SHOULD raise an exception
    #If it raises one, then the test passes
    #If the method/code resolves WITHOUT raising an Exception our unit test fails
    with pytest.raises(Exception): 
        result = calculator.addition("one", 3) #Passing in a string, should raise Exception