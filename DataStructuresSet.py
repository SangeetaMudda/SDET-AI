#list []
#tuple()
#set {}--> not ordered means can get output in any order

fset = {'Sangeeta', 76, True, 'Sangeeta'}
fset.add('mudda')
fset.copy()
fset.pop() # we cannot guartee pop what it will remoev since its not ordered
fset.remove('mudda')
name = 'car'
fset.update(name)
print(fset)