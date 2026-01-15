# dictionary = collectoin of {key:value} pairs
# ordered and changable. NO DUPLICATES

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(thisdict)
print(thisdict["brand"])

# Dictionaries cannot have two items with the same key
# Duplicate values will overwrite existing values:

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
print(thisdict)
print(thisdict["year"])

# Adding an item to the dictionary is done by using a new index key and assigning a value to it:
thisdict["color"] = "red"
print(thisdict)

# .update()
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
thisdict.update({"color":"red"})
print(thisdict)

# The pop() method removes the item with the specified key name:
thisdict.pop("model")
print(thisdict)

thisdict.popitem() # изтрива последният елемент от списъка
print(thisdict) 

del thisdict["brand"]
print(thisdict) 
thisdict.clear()
print(thisdict) 


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}

print(thisdict.values())
print(thisdict.keys())