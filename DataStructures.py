#List
quanity = [10, 11, 12]
special_inventory=['seats', 'break', 'moon']
one_inventory = 'white'
inventory = ['Tyres', 'Coil', 'Plastics', quanity, 'Plastics']

#indexing
#print(inventory[0])

#insertion.
inventory.append('paint')
inventory.insert(1, 'Mirros')
inventory.extend(one_inventory)
#print(inventory)

#deletion
#inventory.clear()
#after_pop = print(inventory.pop(2))
inventory.remove('Coil')
#print(inventory)
countinv= print(inventory.count('Plastics'))
index_inv = print(inventory.index('Plastics', 3, 5))


#print(special_inventory)
special_inventory.sort()
#print(special_inventory)
special_inventory.reverse
#print(special_inventory)
# we can reverse here as seprate or in sort giving reverse=True

new_special_inventory = special_inventory
new_special_inventory_copy = special_inventory.copy()
print(special_inventory)
print(new_special_inventory)
print(new_special_inventory_copy)
special_inventory.append('drivemode')
print(special_inventory)
print(new_special_inventory)
print(new_special_inventory_copy)

