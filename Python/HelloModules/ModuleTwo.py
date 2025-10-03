#I have ModuleOne, a .py file (module) inside of a package called PackageOne (just a folder)
#If I want to use code from my ModuleOne, I need to use "from" and "import"

#From (Package.Module) import (class, function, etc)
from PackageOne.ModuleOne import ClassOne #Import a specific thing from a specific module
from PackageOne import ModuleThree # Import an entire module

#Importing from the same package is easy, you don't need to specify the "from"
#just the "import"
import ModuleFour

class_one = ClassOne()
class_three =  ModuleThree.ClassThree() # Fully qualified name, includes the module as well

#When working with packages and modules that you wrote, it can be helpful to use the 
#fully-qualified names that include the module where the class or function is coming from
#this can make maintaining and working on that code easier later on. 


