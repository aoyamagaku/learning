class Student:
    def __init__(self, name, money):
        self.name = name
        self.money = money


class Course:
    def __init__(self,title, price, capacity ):
        self.title = title
        self.price = price
        self.capacity = capacity
        self.students = []

    def enroll(self, student):
        occupied = len(self.students)
        if self.capacity > occupied and student.money >= self.price and student not in self.students:
            student.money -= self.price
            self.students.append(student)
            return True
        return False


course = Course("Python", 5000, 2)


student1 = Student("Alex", 10000)
student2 = Student("Bob", 3000)
student3 = Student("Kate", 7000)
student4 = Student("Max", 15000)

assert course.enroll(student1) is True
assert student1.money == 5000

assert course.enroll(student1) is False
assert course.enroll(student2) is False
assert student2.money == 3000

assert course.enroll(student3) is True
assert course.enroll(student4) is False

assert len(course.students) == 2
assert student4.money == 15000