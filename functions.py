#Default argument
# def hello(lastname : str, middlename : str, firstname : str = 'world') -> None:
#     """This hello function helps with firstname, lastname and middlename"""
#     print(f'Hello {lastname} {middlename} {firstname}!')

#positional aruguments
#hello('Mudda')

#keyword aruguments
#hello(middlename = 'Jagadeesh', lastname= 'Mudda', firstname= 'Sangeeta')

#args arugumnets whne user dont know the number of aruguments

# def hello(*args):
#     for i in range(len(args)):
#         print(f'index {i} is having value as {args[i]}')

# hello()
# hello('Sangeeta')
# hello('sangeeta', 'mudda')
# hello('sangeeta', 'jagadeesh', 'mudda')

#keyword parameters

def hello(**kwargs):
    for i, key in enumerate(kwargs):
        print(f'index {i} is having key as "{key}" and value as "{kwargs[key]}"')
hello(firstname = 'Sangeeta', middlename = 'Mudda', givenname = 'aditi', lastname = 'sushma')
