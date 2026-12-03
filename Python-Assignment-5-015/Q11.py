import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("welcome.txt", "w")
f.write("Welcome to Python file handling!")
f.close()
print("File created")
