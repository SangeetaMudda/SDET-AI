#first class citizens
#1. Assigning a variable to the function.

# def findsquare(a):
#     return a**2
#Assign function to a variable
#res = findsquare
#here the functionality is in heap memory and findsquare here was a variavle so assignign to to another varibale helps us do this
#print(findsquare(4))
# print(res(4))

#2. passing a function into another function.(call back function)--> here it is mercy on function 1 whihc can call any number oif times.

# def f1(variable1, variable2):
#     print("starting a function")
#     variable1(variable2)
#     print("Ending a function")

# def f2(msg):
#     print(f'Leaning SDTE for AI{msg}')

# def f3(msg):
#     print(f'Learning first class citizen in python{msg}')

# f1(f2, 'using python')
# f1(f3, 'and creating the github portfolio')


#3. Return a function from another function
def f1(msg):
    print(f'f1 called me as {msg}')
    def f2():
        print(f'f2 called as {msg}')
    return f2

res = f1("Sangeeta")
res()
