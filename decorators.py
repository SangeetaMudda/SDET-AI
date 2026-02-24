def f1():
    print("Hello world")
def f2():
    print("Hello AI")

# def f3(val1):
#     print("$$$$$$$$")
#     val1()
#     print("*********")
#     val1()
# f3(f1)

#Now to understand the decorators

def f4(val1):

    def f5():
        print("$$$$$$$$")
        val1()
        print("*******")
        val1()
    return f5

f1 = f4(f1)
f1()
    