employee = {
    'name' : 'Sangeeta',
    'age' : 25,

}
print(employee)
print(employee.keys()) # its not a list or set
print(employee.values()) # its not a lits or set
print(employee.items()) # its of type dict_items holding every entry as a tuple


#conversion
#list

guest_list = ['maddy', 'aadhya', 'sandy', 'Braden', 'maddy']
print(set(guest_list)) # converted to set from list
print(tuple(guest_list))#converted to tuple form list

# cannot convert a list to dict as we need key value pair for dict
# same applies to set and tuple 

#dict
#dict--> list and same can be done for set
print(list(employee))
print(list(employee.keys))
print(list(employee.values))
print(list(employee.items))
print(list(employee).items)[0].index('Sangeeta')