firstname = "Sangeeta"
lastname = "Mudda"
age = 41
passport = True
intro = firstname+" "+lastname+" age is : "+str(age)+" has passport? "+str(passport)
new_intro = f'{firstname} {lastname} , age is : {age} has passport?: {passport}'
print(new_intro)

# function to get the count
print(len(firstname))

# == compairs content while is compares the actual object

new1 = "Sushma"
petname = "new1"
new2 = "Sushma"

if new1 == new2 :
    print("Equal")
else:
    print("Not Equal")

#convert to String

age =99
agestring = str(age)
str(None)
str(True)

# Learning methongs on strings.

Test = "i am Learning how all the different menthods work on string and  how indexing works"
#casing

print(Test.capitalize())
print(Test.upper())

#indexing
print(Test.count('how'))
print(Test.find('moo'))
#print(Test.index('moo'))

# difference between find and index are bith will give the starting index of the substring whne the guven substring is found but whne not found find will give -1 output while 
#index gives error

Test1 = print(Test.replace('how', 'wow')) # just replace as a copy original value still stays as they are immutable.
print(Test)
print(Test.split())
