this_set = {"apple","orange",2,True,1}
print(this_set)
#Unordered means that the items in a set do not have a defined order.
#Set items can appear in a different order every time you use them, and cannot be referred to by index or key.
#True and 1 are seen as the same value, and since sets dont allow for duplicates, only one of them gets printed
#False and 0 are also considered the same value

print(type(this_set))

#Accessing items
for x in this_set:
    print(x)

print("apple" in this_set) #Проверява дали apple е в сетът и връща True или False
print("orange" not in this_set)

#Стойностите в един сет не могат да се променят, но могат да бъдат добавяни или премахнати
this_set.add("banana")
print(this_set)

this_set.remove("apple")
print(this_set)

#To add items from another set into the current set, use the update() method.
vegetables = {"carrot", "eggplant", "cucumber", "pepper"}
this_set.update(vegetables)
print(this_set)

# The object in the update() method does not have to be a set, 
# it can be any iterable object (tuples, lists, dictionaries etc.).
dairy = ["cheese", "milk"]
this_set.update(dairy)
print(this_set)

# To remove an item in a set, use the remove(), or the discard() method.
this_set.remove("carrot")
print(this_set)
this_set.discard("milk") #Note: If the item to remove does not exist, discard() will NOT raise an error.
print(this_set) 
# You can also use the pop() method to remove an item, 
# but this method will remove a random item, so you cannot be sure what item that gets removed.

# The clear() method empties the set
this_set.clear()
print(this_set)
# The del keyword will delete the set completely
del this_set