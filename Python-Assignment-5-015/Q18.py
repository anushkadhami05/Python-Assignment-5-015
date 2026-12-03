import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
f = open("student_details.txt", "w")
f.write("Name: " + name + "\n")
f.write("Roll No: " + roll + "\n")
f.write("Marks: " + marks + "\n")
f.close()
print("Details saved")
