import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("students.txt", "w")
names = ["Anushka", "Riya", "Aman", "Kunal", "Neha"]
for name in names:
    f.write(name + "\n")
f.close()
print("Names written")
