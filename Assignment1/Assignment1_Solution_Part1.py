# Assignment 1: Student Record Manager Part 1

class Student:
    def __init__(self, name, student_id, courses_and_grades):
        self.name = name
        self.student_id = student_id
        self.courses_and_grades = self.validate_and_convert(courses_and_grades)
        
    def validate_and_convert(data):   
        if isinstance(data, dict):
            return data
        else:
            try:
                return {course: grade for course, grade in data}
            except Exception:
                raise TypeError("courses_and_grades must be a dict or an iterable of (course, grade) pairs")

    
    def get_average_grade(self):
       grades = self.courses_and_grades.values()
       sum = 0
       for grade in grades:
            sum += grade
        
       return sum / len(grades) 
            
    def add_course_and_grade(self, course_name, grade):
        self.courses_and_grades[course_name] = grade
    
    
    def get_honors_courses(self, threshold=90):
        honors_courses = []
        for course, grade in self.courses_and_grades.items():
            if grade >= threshold:
                honors_courses.append(course)
        return honors_courses
    
    def get_unique_grades(self):
        return set(self.courses_and_grades.values())


