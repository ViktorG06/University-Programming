# Създайте конструктор с параметри д1 д2 д3 и инициализирайте така, че д1 да е най-малката стойност, 
# д2 да е средната стойност и д3 да е най-голямата.
#  Дефинирайте str и създайте метод equals, който проверява дали трите стойности са равни
# Напишете метод print, който разпечатва информацията за текущия ...

# Създайте клас Triangle, който наследява main figure. ИНиц данните с конструктор, който наследява първия клас
# Ако д1 д2 и д3 са отриц или не отг на условията за триъгълник, определете TriangleException
# Деф метод getArea, getPerimeter като единият намира лицето, а другия намира периметъра. Херовнова форма

# Деф equals, който сравнява дали два триъгълника са еднакви по площ
# Деф similar, който е статичен и по два зададени пар проверява дали триъгълниците са подобни

# Деф Triangle Exception

# Напишете главната програма
import triangle_exception
import plain_figure
import math

class Triangle(plain_figure.PlainFiigure):
    def __init__(self,d1,d2,d3):
        if d1 <= 0 or d2 <= 0 or d3 <= 0:
            raise TriangleException("d1,d2,d3 MUST be positive")
        elif d1+d2<d3 or d1+d3<d2 or d2+d3<d1:
            raise TriangleException("Not a triangle")
        super.__init__(d1,d2,d3)

    def getArea(self):
        p = self.getPerimeter()/2
        return math.sqrt(p*(p-self.d1)*(p-self.d2)*(p-self.d3))
    def getPerimeter(self):
        return self.d1+self.d2+self.d3
    def equalf(self,pf):
        return self.getArea()==pf.getArea()