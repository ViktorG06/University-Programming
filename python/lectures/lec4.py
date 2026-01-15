
# s = set()
# print(type(s),s)
# s = {1,2,3,4,5,1} #в сетовете няма подреденост на елементите. Те също трябва да бъдат само уникални
# print(s)

# s = {x for x in range(10) if x%2==0}
# print(s)

# s1 = {1,2,3,4,5}
# s2 = {1,2,6,7}
# print(s1.difference(s2))
# print(s1.union(s2), s1|s2) #множеството е мютабъл. С други думи можем да променяме
# print(s1.intersection(s2), s1&s2) #сечение на множества
# print(s1.symmetric_difference(s2), s1^s2)
#  #елементите се записват в произволен ред

# s.clear() #изчиства сета, но не го трие
# print(s)
# del s #трие сета
# #print(s)

# s1.difference_update(s2) #remove all elements of another set from this set
# print(s1,s2)

# s1 = {2,4,1,2,3}
# s1.symmetric_difference_update(s2) #update set with symmetric difference of another
# print(s1,s2)

# s1.intersection_update(s2)
# print(s1,s2)

# s2.update([1,11,32,3,4,"add"]) #update the set with the union of itself and others

# #s1.add([1,11,22])
# s1.add(1)
# print(s1)
# print(s1.issubset(s2),s1.issuperset(s2)) #Проверява дали всеки елемент в единият списък се намира в другия.
#                                          # True if all elements of s1 are in s2, and if s1 contains all elements of s2

# fs = frozenset([1,2,"abd"]) #immutable unordered collection of unique elements. Не може да се променя
# print(fs)

# year = input("Input year: ")
# print(type(year), year)
# syear = set(year)
# print(type(syear), syear)
# print(len(syear)==len(year))


# dict - речник
dick = {}
print(type(dick),dick)
dick = {1:"one",2:"two"} #улесняване на търсенето.
print(dick)
print(dick[2])
dick[3] = "three"
print(dick)
dick[2] = "two"
print(dick)
print(dick.get(4)) # Връща всички ключове от 5ти до края
print(dick.get(4,11)) # Връща всички ключове от 5ти до 10ти
print(dick.items())
print(dick.keys()) # Връща всички ключове
print(dick.values()) # Връща всяка стойност

for k,v in dick.items():
    print(k, "->", v)
for k in dick.keys():
    print(k)
for i,v in enumerate(dick.values()):
    print(i, v)
for i,d in enumerate(dick.items()):
    print(i, d)
