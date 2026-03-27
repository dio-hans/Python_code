# an operator is a symbol or a character that tells a computer what to do
# = assignment operator.
# the values are called operants eg 1,2,3,4,5
# an operant is what an operator works upon 
# we have 6 ioerators i  python ie;
# 1. arithmetic operators(mathematical)
# 2. assignment operators
# 3. comparison operators
# 4. logical operators
# 5. special operators
# 6. bit-wise operator
#Additional
num1, num2 = 10,20
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
#floor division
# this ignores the numbers after the decimal place and gives you an integer
print(num1 // num2)
 # this below is num1 to power num2
print(num1 ** num2)
"""

below;
% is called modulo operator
you can not devide 10 by 20 without getting a float,
 so num1 is returned the way it was
 so, % gives you the remainder.
 it is interested in the remainder after division
"""
print(num1 % num2)
#assignment oprators; we use them to store a value in the memory or variable
name = "Diomede"
# another assignment operator is additional assignment
num1 += 2
print(num1)
num1 -= 2
print(num1)
num1 *=2
print(num1)
num1 /=2
print(num1)
num1 //=2
print(num1)
# all mathematical operators can be used for assignment
# comparison operator
print(num1 == num2) # == compqres if num1 is = to num2
print(num1 != num2) # '!' means 'not'
print(num1 > num2)
print(num1 < num2)
print(num1 >= num2)
print(num1 <= num2)
#logical operators 
print((num1 < num2 ) and (num2 > num1))
print((num1 > num2 ) or (num2 > num1))
# special operators (identity and membership)
# identity operators ( is and is not)
print(num1 is not num2)
print(num1 is num2)
# membership operators (is and is not in)
name = "Diomede"
print("1" in name)
