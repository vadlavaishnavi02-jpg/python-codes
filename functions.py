# Functions
#syntax
def function_name():
    print("hello,world!")
function_name()

# ex
def greet():
    print ("Welcome to python function")
greet()

#passing parameter and arguments
def greet_user (name):
    print("hello",name)
greet_user("vaishuu")

# function argument types
# positional arguments
def add (a,b):
    print("sum is",a+b)
add (5,10)

# keyword argument
def introduce(name,age):
    print(f"My name is {name} and i am {age} year old")
introduce (age=17,name="vaishu")

# deafult argument
def greet (name="guest"):
    print ("hello,",name)
greet()
greet("vaishu")

 # scope of variables:
x= 100
def function():
    y= 50
    print("inside function,x=",x)
    print("inside function,y=",y)
function()
print(f"out function x={x}")

