from models.person import Person

class Student(Person):

    studentCount = 0

    def __init__(self, name, surname, age, studentID, scholarship):
        super().__init__(name, surname, age)
        self.studentID = studentID
        self.scholarship = scholarship
        self.__grades = []

        Student.studentCount +=1


    def addGrade(self, newGrade):
        if newGrade <= 0 or newGrade <=12:
            self.__grades.append(newGrade)
            print(f"Graded Added newGrade : {newGrade}")
        else:
            print("Grades must be between 0 and 12")

    @property
    def grades(self):
        return self.__grades.copy()

    def getAvarage(self):
        if len(self.__grades) == 0:
            return 0

        return sum(self.__grades) / len(self.__grades)

    def __str__(self):
        return f"StudentID: {self.studentID}{super().__str__()}"

    @classmethod
    def getStudentCount(cls):
        return cls.studentCount
    


