from dataclasses import dataclass,field

@dataclass
class Course:
    courseID: str
    tittle: str
    teacher: object
    students: list = field(default_factory=list)


    def addStudent(self, newStudent):
        if newStudent not in self.students:
            self.students.append(newStudent)

    def removeStudent(self, removeStudent):
        if not self.students:
            print("Students date empty")
            return
        
        if removeStudent in self.students:
            self.students.remove(removeStudent)
            print(f"This student deleted {removeStudent}")
        else:
            print("Student Not Found.")

    def __len__(self):
        return len(self.students)
            
