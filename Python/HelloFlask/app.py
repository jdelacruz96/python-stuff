# Importing the things that I need from flask
from flask import Flask, request 

#This tells flask where to look for resources
# __name__ is a reference to the module that we're in
# You could also define your routes in another module if you wanted to, then give
# the Flask constructor that module's name
app: Flask = Flask(__name__) 

#Dictionary with fake user data, key is the username, value is an email
user_data_set = { "user1": "email1@fnma.com", "user2": "email2@fnma.com" }

# Once we import flask (after pip installing it) we can just... start writing our routes

#Basic anatomy of a flask route via our helloworld endpoint method

# @app.route() - this annotation connects a given url (route) to the method it's placed above
# Inside the parenthesis in @app.route() we have two arguments we pass it
# The first is the url, you add it to the domain name (in our case localhost) to find the route, just like in Java/Spring
# The second sets the HTTP verb
@app.route("/hello", methods=["GET"])
def hello_world():
    # The return of an endpoint method cannot be anything - ultimately this will be sent back
    # as a string in the response body
    # Flask can handle strings, dict, tuples, response instance, or WSGI callables (more advanced, beyond our training)
    # Anything else (numbers, custom classes, etc) must be converted to string via casting or calling the __str__() method
    # before being returned
    return "Hello World" # for our little demo, we'll just focus on strings, dict, tuples

# I can easily add path params by placing them inside <> brackets
@app.route("/greeting/<name>", methods=["GET"])
def greeting(name: str): #make sure your method takes in your path param, with identical name
    return f"Hello {name}, welcome to my little flask api!"

# If we know what verb we want to use, and the endpoint will ONLY handle one verb, just use this shorthand
# app.get(), app.post(), etc
@app.get("/users")
def get_user_data():
    return user_data_set

# Query parameters
# the url we target will be something like this: http://127.0.0.1:5000/userdata?query_param=value
@app.get("/userdata") 
def query_user_data():
    #Instead of getting back everything from our user data set, we can filter with a query parameter
    #Notice we don't take it in as a function argument, instead we use the request object
    query = request.args["user"]
    
    #Once we get the query parameter as a variable, we use it to lookup something in our dictionary
    return user_data_set[query]
    
    

#This will go at the bottom of my file below all my endpoint methods
app.run() #this tells flask to start our little backend server. We never created a shutdown
#method, so we'll just manually kill this every time.