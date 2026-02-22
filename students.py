# approach 1: with an intermediary class(direct refeerence)
class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []  # Stores related Course objects

    def enroll(self, course):
        if isinstance(course, Course) and course not in self.courses:
            self.courses.append(course)
            # Establish bidirectional relationship
            course.students.append(self)


class Course:
    def __init__(self, title):
        self.title = title
        self.students = []  # Stores related Student objects


# Create students and courses
student1 = Student("Alice")
student2 = Student("Bob")

course1 = Course("Math 101")
course2 = Course("History 201")

# Enroll students in courses
student1.enroll(course1)
student1.enroll(course2)
student2.enroll(course1)

# Checking student-course relationships
print(
    f"{student1.name} is enrolled in: {[course.title for course in student1.courses]}")
# Output: Alice is enrolled in: ['Math 101', 'History 201']

print(
    f"{course1.title} has students: {[student.name for student in course1.students]}")
# Output: Math 101 has students: ['Alice', 'Bob']
