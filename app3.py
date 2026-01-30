from models.classroom import Classroom
from models.student import Student

oop = Classroom("OOP")
oop.add_student(Student(1,"Alice",20,"s101"))
oop.add_student(Student(2,"Kim",22,"s102"))
print(f"{oop.name} registered {len(oop)} student")
oop.add_student(Student(3,"Jai",10,"s103"))
print(len(oop))
print("STudent in class")
for i in range(len(oop)):
    print(oop[i])