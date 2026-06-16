class Person:
    def walk(self):
        print("person is walking")

    def talk(self):
        print("person is talking")
class Teacher(Person):
    def teach(self):
        print("teacher is teaching")
class Student(Person):
    def study(self):
        print("student is studying")

t = Teacher()
s = Student()

print("teacher:")
t.walk()
t.talk()
t.teach()

print("student:")
s.walk()
s.talk()
s.study()