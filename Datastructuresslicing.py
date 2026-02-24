name = 'AI Learning'
Inventory_list = ['Seats', 'parts', 'tyres']
Inventory_set = {'Seats', 'parts', 'tyres'}
Inventory_tuple = ('Seats', 'parts', 'tyres')
employee = {
    'name' : 'sangeeta',
    'age' : 34,
    'dob' : 85
}

# slicing notation
#we take a slice from the iterable we give start stop and then step points to slice for string

print(name[3:6:1])
print(Inventory_list[1:3:1])
print(Inventory_tuple[1:3:1])
#print(name[3])
#Inventory_set[1] # this is not allowed since it is not order and no indexing
# print(Inventory_list[2])
# print(Inventory_tuple[0])
#for reverse:
print(name[::-1])
print(list(employee.items())[0::2])