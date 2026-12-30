'''
#boolean --> validation and checking cases
password = True
print(type(password))
print(2+35+True+2+5j)
# int,float,bool,complex can perform arthematic oeration
# Sequence Types --->List,Strings,Sets,FrozenSets,Mapping(Dict)

# Sequence is a collection of ojects (same/different)
# List --> A list is a Mutable,ordered,indexed,heterogenous,sequence type

# we will enclose it in square brackets,we sep by commas
'''
'''
subject =['python',1.5,'sql',1.5,'aptitude',5+5j]
print(subject)
print(type(subject))
print(len(subject)) #length()which return the no.of items in a collection
print(subject[5])

#Mutable --> we can modify the elements in the collections
subject[0]= 'fastapi'
print(subject)
'''
#types casting for above lists--->int,float,bool,complex
'''
yoi = [1,2,3,4,5]

print(float(yoi)) # it gives an error because arugument should be string or
'''
'''
# real number
e = ['python','sql']
print(bool(e))
'''
'''
#Strings----> Sequence of unicode characters where use single,double
# Strings are Indexed,Ordered,Immutable sequence
#name = 'Codegnan'
#n = 'vizag'
#print(type(name))
#print(len(name))
#a = '1.5'
#print(int(a))
#print(type(a))
e = [1, 2, 3]
f = str(e)
print(f)
print(len(f) )
'''
#a ='abhi'
#a[0] = 'c'
#print(a) # this gives an error because we cannot change the character inside the
#string, we can only be able to change the string

#Tuples ---> It is an Indexed,ordered,Immutable sequence,we use parenthesis
#to denote the data

a = (1,2,'abhi')
#print(type(a))
#print(len(a))
# convert bool,int,float,str,list
b = str(a)
print(b)
c = list(a)
print(c)
#d = bool(a)
#print(d)
c[0] = 'a'
print(c)





























