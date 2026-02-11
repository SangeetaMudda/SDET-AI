quanity = [10, 11, 12]
special_inventory=('seats', 'break', 'moon')
one_inventory = 'white'
inventory = ['Tyres', 'Coil', 'Plastics', quanity, 'Plastics']

special_inventory.count('seats')
print(special_inventory)
special_inventory[0] = 'blackseats' # this thorus error since tuple is immutable cannot be modified.