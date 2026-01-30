from models.person import Person
from models.student import Student
from models.staff import Staff

person= Person(12456885545,"kim",19)
student = Student(12345678911,"bas",13,35110)
staff = Staff(987465123,"win",15,36112)

# print(f"Studend personal ID: {Student.pid} ")

def get_person_info(person):
    print(isinstance(person, Person))
    return f"Name: {person} , Age:"

get_person_info(person)
get_person_info(student)
get_person_info(staff)


class Empolyee:
    pass

manager = Empolyee()
get_person_info(manager)

print(person)
print(student)
print(staff)