# List Practice
# Create a list of 10 integers.
# Print the sum, maximum, and minimum.
# Replace the 3rd element with the value 100.
# Reverse the list without using .reverse().
thisList = [1,4,6,2,53,2,23,90,12,76]
print(sum(thisList))
print(max(thisList))
print(min(thisList))

thisList[2] = 100
reverseList = []
for i in thisList:
    reverseList.insert(0,i)
print(reverseList)

#Set Practice

# Create two sets:
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
# Print:
# The union, intersection, and difference (A - B and B - A).
# Check whether A and B are disjoint.

print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(B.difference(A))
print(A.isdisjoint(B)) # Two sets are disjoint if they have no elements in common.

# Tuple Practice
# Create a tuple with 5 strings.
# Print the first and last element.
# Try to change one element — what happens? Why?
thisTuple = ("orange","apple","banana","pomegranete","lemon")
print(thisTuple[0])
print(thisTuple[-1])
# Changing an element will give us an error, because tuples are immutable/unable to be changed

# Dictionary Practice
# Create a dictionary that stores 3 students and their grades.
# Add a new student.
# Update one student’s grade.
# Print all student names (keys) and grades (values).
gradebook = {
    "Ivan": 4,
    "Milen": 6,
    "Kris": 2,
}
gradebook.update({"Vasil":5})
gradebook.update({"Kris":3})
print(gradebook)