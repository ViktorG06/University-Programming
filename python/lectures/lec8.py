# from StudentError import StudentError  <- очаква се да е отделен файл

class Student:
    def init(self,fNum=0,name="",avMark=0,group=[]):
        self.fNum = fNum
        self.name = name
        self.avMark = avMark
        self.group = group

    except ValueError as e:
        print(e)
    except StudentError as e:
        print(e)
    print(group)

    def str(self):
        return f"fNum: {self.fNum}, name: {self.name}, avMark: {self.avMark}"
    def repr(self):
        return f"fNum: {self.fNum}, name: {self.name}, avMark: {self.avMark}"

    def addStudent(self,student):
        if student not in self.group:
            self.group.append(student)
    def delStudent(self,student):
        if student in self.group:
            self.group.remove(student)

    def delStudentByFNum(self, fNum):
        for i in range(0, len(self.group)):
            student = self.group
            if student.fNum ==fNum:
                self.group.remove(student)
                return 

    def delStudentByAvMark(self, avMark):
        stlist=[]
        for student in reversed (self.group):
            if student.avMark <= avMark:
                stlist.append(student)
                self.group.remove(student)
        return stlist


    def getNum (self):
        return self.fNum
    def selFNum(self,fNum):
        if fNum <= 0:
            raise ValueError ("Not a valid Faculty number")
    def setName(self,name):
         if name == "" or len(name) <2:
              raise StudentError
    def getAvMark(self):
        return self.avMark
    
class StudentError(Exception): # Отделен файл
    def __init__(self,*args):
        super().__init__(*args)