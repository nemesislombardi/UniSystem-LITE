from models.person import Person

class Teacher(Person):

    teacherCount = 0

    def __init__(self, name, surname, age, teacherID,salary):
        super().__init__(name, surname, age)
        self.teacherID = teacherID
        self.__salary = salary
        self.courses = []

        Teacher.teacherCount +=1

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, newSalary):
        if newSalary < 0:
            print("Salary cannot be zero.")
        else:
            self.__salary = newSalary
            print(f"New salary: {newSalary}")

    def addCourse(self, newCourse):
        self.courses.append(newCourse)

    def __str__(self):
        return f"TeacherID: {self.teacherID}\nSalary: {self.__salary}{super().__str__()}"

    @classmethod
    def getCountTeacher(cls):
        return cls.teacherCount

    
