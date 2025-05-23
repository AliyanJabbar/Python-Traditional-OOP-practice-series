# using self 
# Assignment: Create a class Student with attributes name and marks. Use the self keyword to initialize these values via a constructor. Add a method display() that prints student details.

import utils.session
class Student: 
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks 
        
    def display(self):
        print(f"Student's name is {self.name} and has obtained marks: {self.marks}")
    

student1 = Student("Ali",85)
student1.display()
