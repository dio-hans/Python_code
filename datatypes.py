# data types are catefories of values that we store in the memory
# 1 numeric eg int, float, complex
# 2 string
# sequence eg list, tuple, and range
# mapping data type eg dictionary
# boolean
# set
# numerics, intergers{int} are any numbers from 0 to any number
my_num = 200
print(type(my_num))
# a float is any number with a decimal point
my_num = 200.0
print(type(my_num))
# let my_num = 200; or var my_num = 200; if its c language, you would say int
# complex number are numbers with 2 parts; real numbers and imaginary parts
num1 = 2+3j
# string is a collection of characters eg our names, any values in quotes
name = "dorcus"
my_num = "200"
#the process of creating a variable is what we call declaring
# the process of giving a value to a variable is called initializing or assigning
# in python we declare and initialize once or at the same time
# sequence datatype
# sequences are datatypes that can store more than one value 
# the first sequesnce is called a list
# a list
numbers = []
numbers2 = [5, 10, 15]
print(name)
print(type(numbers2))
print(numbers2)
print(numbers2[-1])
print(numbers2[0])
print(numbers2[2])
print(numbers2[1] + numbers2[-1])
my_stuff = ["Ozzy", 10, 29, [40,60]]
print(my_stuff[-1][-2])
print(my_stuff[3][0])
animals = ["cat", "dog", ["fish", "shark", ["rat", "duck", ["donkey"]]]]
print(animals[2][2][0])
print(animals[-1][-1][-2])
print(animals[2][2][2][0])
 # list continued
my_stuff.append(1000)#append means adding so we are adding a value in the list
print(my_stuff) 
my_stuff.pop()#pop removes the value at the end of a list
print(my_stuff)
#tuple
"""
a tuple is like a list and takes more than one value,
identified by parenthesis
"""
my_tuple = ("Anu", "frieda","ella", "cristy")
print(my_tuple[-1]) # tuples are immutable ie you cant change anything inside
# compiled is typed and when you remove a single value, the whole thing fails to work
# dynamic is interpreted, and when it meets an error, it stops
#datatype, mapping. this is a collection of values identified by their own or custom keys eg
car = {"name":"G-wagon", "model":"2025", "type":"mercedes", "color":"black"}
# top line is a dictionary coz all the keys are interpreted by their values
print(car.keys())
print(car.values())
#below am updating our dictionary with diff values
car["name"] = "ultra luxury sedan"
print(car.values())
print(car["model"])
my_things = {10,20,30,10,20}
# a set is an unordered unique values
print(my_things)
my_things.add(50)
print(my_things)
my_things.discard(10)
print(my_things)
#intersection
set1 ={1,2,3,4,5}
set2 = {3,5,6,7}
#union of sets
print(set1 | set2)
#difference
print(set1 - set2)
#a symetric difference, elements in either sets but not in both
print(set1 ^ set2)
