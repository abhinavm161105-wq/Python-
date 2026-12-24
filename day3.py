'''
#Literals,Punctuators,Operators..
#Literals --> constant assigned to variables
x = 'X-men' # here X-men is literals..
y = 'doctor-doom' # doctor-doom is literals
z = 4 # 4 is literals
print(type(x))# type is used to find the datatype of variable
print(type(y))
print(type(z))
'''
'''
#Punctuators ---> they help us to help in storing the data ==> [],{},()
#[] --> (square brackets) ==> Lists
# () --->Tuples
#{} ---> dictionaries and sets

#Operators
# Operators perfrom operations over operands



#  "+, -, *, /, **, %, //"
price = 1250
discount = 0.10
tax = 0.05
bill = price - (price*discount)
last_final_bill = bill * tax
final_bill = bill - last_final_bill
print(final_bill)
'''
'''
#Datatypes ---> built-in datatypes--->numeric datatypes,boolean datatypes
#None types,sequence(collections) ---> strings,lists,typles,sets,dictionaries

#Python by default allow types

#Numeric --> int,float,complex

#int --> Fixed quantites-->0-9

age = 21
print(age)
print(type(age))

#float --> decimal value used in weights,current,voltage
discount = 0.05
current = 2.5
voltage = 12.5
rainfall = 25
print(type(voltage))
'''
'''
#complex ---> real and imaginary
 # in maths 'i' is taken as imaginary no but in python
 # 'j' is taken as imaginary number
data = 2+3j  # 
print(data)
print(type(data))
'''
'''
# Boolean ---> Validation True/False
valid = True
print(valid)
print(type(valid))
'''

#TypeCasting ---> Converting one type to another type
#int --> float,complex,boo
#Every built-in datatypes is a built in function
'''
age = 9
a = float(age)
b = complex(age)
c = bool(age)
d = bool()
print(a)
print(b)
print(c)
print(d)
'''
 #float to int,complex,bool
 # bool to int,complex,float
 # complex to bool,int,float
'''
 #float to int,complex,bool
num = 15.2
a = int(num)
b = complex(a)
c = bool(a)
print(a)
print(b)
print(c)
'''
'''
# bool to int,complex,float
valid = False
a = int(valid)
b = float(valid)
c = complex(valid)
print(a)
print(b)
print(c)
'''
# complex to bool,int,float
comp = 1+2j
a = bool(comp)
b = int(comp)
c = float(comp)
print(a)
print(b)
print(c)

 
 






















