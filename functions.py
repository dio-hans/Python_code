# a function is a a named block of code that performs a specific task 
def add():
    num1, num2 = 20, 10
    print(num1 + num2)
# the above code(function) is going to be ignored until is is called upon
add()
def even():
    for number in range(10):
        if number % 2 == 0:
            print(number)
even()
# functions are self-contained, meaning any variablr within the function cant be accessed outside that function
def my_stuff():
    num1, num2 = 30, 50
    num3 = 10
    print(num1 + num2 + num3)
#print(num1)
#otherwise , the variable in a function are private or local to only the function
# my_stuff()
def my_input():
    name = input("please enter your name:")
    print(name)
my_input()