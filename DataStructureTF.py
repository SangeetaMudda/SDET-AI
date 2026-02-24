is_valid = True
#An value taht is cinveretd is true is trythy and value when converetd to bollena and gives false it is falsy
name = 'Sangeeta'
lastname = ''
#falsy: '', 0, 0.0, False, [], (),{}
#Truthy all values other the above will be truthy

bool_val = bool(name)
if bool_val:
    print("truth")
else:
    print("false")