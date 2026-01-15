# zad 4
# class Shape():
#     def __init__(self,shape,face=0):
#         self.shape = shape

#     def makeShape(self):
#         if self.shape.lower() =="circle":
#             radius = float(float(input("Enter radius: ")))
#             try:
#                 if radius > 0:
#                     c = Circle(radius)
#                     print(f"Face: {c.face()}")
#             except:
#                 print("Please enter a valid number!")     

#         if self.shape.lower() =="square":
#             length = float(float(input("Enter length: ")))
#             try:
#                 if length > 0:
#                     s = Square(length)
#                     print(f"Face: {s.face()}")
#             except:
#                 print("Please enter a valid number!")
# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius = radius
    
#     def face(self):
#         return (self.radius ** 2) * 3.14

# class Square(Shape):
#     def __init__(self,length):
#         self.length = length

#     def face(self):
#         return self.length ** 2

# obj = Shape("square")
# obj.makeShape()



# zad 6
# class TriangleChecker:
#     def __init__(self,side1,side2,side3):
#         self.side1 = side1
#         self.side2 = side2
#         self.side3 = side3

#     def is_triangle(self):
#         try:
#             if self.side1 > 0 and self.side2 > 0 and self.side3 > 0:
#                 print("Ура! Можете да построите триъгълник!")

#             elif self.side1 < 0 or self.side2 < 0 or self.side3 < 0:
#                 print("Нищо няма да работи с отрицателни числа!")

#             elif self.side1 == 0 or self.side2 == 0 or self.side3 == 0:
#                 print("Жалко, но не можете да направите триъгълник от това!")
#         except:
#             print("Трябва да въведете само числа")
            
#     def get_triangle_type(self):
#         if self.side1 == self.side2 == self.side3:
#             print("Равностранен")
#         elif self.side1 == self.side2 or self.side2 == self.side3 or self.side1 == self.side3:
#             print("Равнобедрен")
#         else:
#             print("Разностранен")

# t1 = TriangleChecker(3,3,3)
# t1.is_triangle()
# t1.get_triangle_type()



# zad 7 
class Food:
    def __init__(self,carbs,protein,fat):
        self.carbs = carbs
        self.protein = protein
        self.fat = fat

    def calories(self):
        calorie_count = 4 * self.carbs + 4 * self.protein + 9 * self.fat

class Recipe:
    def __init__