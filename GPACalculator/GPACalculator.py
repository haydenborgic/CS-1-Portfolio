#GPACalculator.py




"""
This program will calculate a person GPA using a custom class and custom methods.
"""



class Course:
    """The Course Class is used to store a course's name, credit, and grade."""
    
    
    def __init__(self, name, credit, grade):
        self.name = name
        self.credit = credit
        self.grade = grade
        
    @property             #Property for credit     -  Ensures credit is positive
    def credit(self):
        return self._credit
    
    @credit.setter
    def credit(self, credit):       #Setter for credit
        if credit < 0:
            raise ValueError("Credits must be a positive integer.")
        self._credit = credit
            
    @property   #Property for grade    -    Checks for Grade Validity
    def grade(self):
        return self._grade
    
    @grade.setter       #Setter for grade
    def grade(self, grade):
        if grade == "A" or grade == "B" or grade == "C" or grade == "D" or grade == "F":
            self._grade = grade
        else:
            raise ValueError("Grade must be A, B, C, D, or F.")
        
            
    
    def __repr__(self):
        self.name = self.name.upper()
        return (f"{self.name}, {self.grade}, {self.credit} credits")
    
    def getPoints(self, grade):
        if grade == "A":
            points = self.credit * 4
        if grade == "B":
            points = self.credit * 3
        if grade == "C":
            points = self.credit * 2
        if grade == "D":
            points = self.credit * 1
        if grade == "F":
            points = self.credit * 0
        return points
    
    
    
def calculateGPA(course_list):
    points1 = 0 
    creditTotal = 0
    for course in course_list:
        points1 += course.getPoints(course.grade)
        creditTotal += course.credit
    return points1 / creditTotal
    
    
    
    
number_of_courses = int(input("How many courses have you taken? "))
if number_of_courses < 0:
    raise ValueError("Number of courses must be a positive integer.")
    
courseList = []
courseGrades = []

    
for i in range(number_of_courses):
    courseName = input(f"What is the name of course {i+1}? ").upper()
    courseGrade = input("What grade did you get? ").upper()
    courseGrades += [courseGrade]
    courseCredit = int(input(f"How many credits is course {i+1}? "))
    course1 = Course(courseName, courseCredit, courseGrade)
    print(course1)
    courseList += [course1]
    
courseGrades.sort()

print("\nYour grades in order are:\n")
for i in courseGrades:
    print(i)

    
gPA = calculateGPA(courseList)

print(f"\nYour GPA is: {gPA}")
    
    
    
    
    
    
    
    
    
    
    
    
    
    