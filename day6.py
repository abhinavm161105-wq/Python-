#comparison operator(relational operator)
# <.>,<=,>=,==,!= result is always boolean
#print('abhinav'>5)
# Assignment Operator --> These operator help us to assign,update the values
# #=,+=,-=,*=,/=,//=
#x,y = 4,5
#print('abhinav'>'mishra') --> it checks the first number a and m which is bigger
# m is bigger and a is smallest its because 'a' comes first 'm' comes after a
# so m>a so this will gives false
#x += y # --> it means x = x+y
#print(x)
#print(y)
#a,b = 'abhinav','mishra'
#b +=a
#print(b)
#print(ord('A'))#  ASCII values for capital letter starts from 65(A) to 90(Z)
# ord is an fucntion known as ordinal
#print(ord('a')) # ascii value for lower case a is 97(a) to 122(z)
#which means lowercase 'a'> uppercase 'A'
#every sumbol has some ascii values 
#Logical Operator--> They rely on multiple condition i.e we have
# 'and', 'or','not'
# 'and' means it should satisfied all the give condition
# 'or ' means it should satisfied any of the given condition
#Membership Operator --> will check for the existence in a collection
# 'in' ,'not in'
#student = ['abhinav','python','java','sql']
#print('abhinav' in student ) # it gives true as abhinav is inside student collection
# marks= ['24' in '245'] numeric string--> # it give true why because 24 is
#in string form
# it take 2 as an chracter and check that whether '24' in '245'
#print(24 in range(1,25)) range is an inbuilt function
# Input formatting --> accept from the user
# input
#name  = input("enter a number")
#print(name)
#by this we can take input from the user
#input() function can accept any type but the result is always --> str datatype

#Integer Input
#score = int(input("Enter a number:"))
#print(score)
#print(type(score))
#a = int(input("Enter a number"))
#b = int(input("Enter second number"))
#c = complex(a*b)
#print(c)

#price =300 ,dicount =10, tax = 5 what is final price
#price = float(input())
#discount = float(input())
#tax = float(input())
#discount = (100- discount)/100
#tax = (100 + tax)/100
#last_secound = price * discount
#final_price = last_secound * tax
#print(final_price)
# age,integer,marks

# mutiple integer input
#age,score,marks = map(int,input().split()) #space separated values
#print(age)
#print(score)
#print(marks)
#age,score,marks = map(int,input().split(',')) # comma separated values
#print(age)
#print(score)
#print(marks)
#student,marks = map(str,input().split(','))
#print(student,marks)
#marks = list(map(str,input().split()))
#print(marks)
#marks = list(map(int,input().split()))
#print(marks)
#Identity Operator

#IDENTITY OPERATORS-->these operators will help us to verify the identity of an
#object -->refer memory location
# is , is not ---> id()
#a = 25
#b = 25
#print(id(a))
#print(id(b))
#print(a is b)
#a = [1,2,3]
#b = a
#print(id(a))
#print(id(b))
#c = [1,2,3]
#print(id(a)) 
#print(id(c))
#print(a is c)  # as we can see that in a memory we are allocating the list of
#[1,2,3] and for c the literals are same(values are same) but c is storing the
# memory as another id that is why when we compare the memory allocation of
# a and c we get the different id

# Bitwise Operator:perform bitwise operation
# &,|,^ 


















































