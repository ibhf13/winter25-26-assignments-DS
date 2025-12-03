# Assignment 1: Student Record Manager Part 2

from Assignment1_Solution_Part1 import Student

all_students = []
iebo = Student("Iebo", "S001", {'Math': 95, 'Sports': 65, 'History': 95})
mario = Student("Mario", "S002", {'Math': 75, 'Sports': 65, 'History': 80})
natasha = Student("Natasha", "S002", {'Math': 87, 'Sports': 99, 'History': 92})
mike = Student("Mike", "S002", [('Math', 70), ('Sports', 69), ('History', 82)])

all_students.extend([iebo, mario, natasha, mike])

for student in all_students:
    avg = student.get_average_grade()
    if avg > 80:
        honors = student.get_honors_courses()
        print(f"\n{student.name} has an excellent average of {avg:.1f} and the following honor courses: {honors}")
    else:
        student.add_course_and_grade("Study Skills", 100)
        print(f"\nAdded 'Study Skills' with grade 100 to {student.name}. New average: {student.get_average_grade():.1f}")
    
    


