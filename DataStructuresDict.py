employee = {
    'name' : 'Sangeeta',
    'age' : 42,
    'sex': 'F',
    'work': 1
}

val1 = employee.get('name')
print(val1)
employee.pop('sex')
print(employee)
employee.popitem()
print(employee)
print(employee.keys())
print(employee.values())
print(employee.items())