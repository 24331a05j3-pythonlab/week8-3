d = {'name': 'Ram', 'age': 20, 'city': 'Delhi'}
print("Keys:", d.keys())
print("Values:", d.values())
print("Items:", d.items())
d.pop('age')
print("After pop:", d)
del d['city']
print("After delete:", d)