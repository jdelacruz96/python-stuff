# Python has 4 scopes: Local, Enclosing, Global, Built-in 

#Built-in is exactly what it sounds like: Its things built into the language itself.
#Things like keywords, control flow statements, etc. 

#Global scope
#This variable is globally scoped, I can work with this anywhere inside my file. 
#Global scope is anything defined inside of the python module (i.e. the .py file we are in)
name = "Jonathan"

#Local scope
#Local scope is visible within the code block it was declared in. Code blocks
#being things like functions, if-else, loops, etc.
def local():
    trainer = "Kyle"
    print(trainer)

#Enclosed scope
def local_and_enclosed():
    team = "Eagles" #This is locally scoped. Available within my function, not outside it.
    
    #Function within a function is an enclosed namespace. Same lifecycle as parent function
    #has access to all parent function variables. HOWEVER: THis enclosed function cannot see
    #things in the global scope. 
    def enclosed():
        return team #This works, because the enclosed function has access to parent function's local scope
        #If I try to return team without defining first in the parent function local scope
        #I'll get an error. 
        
    