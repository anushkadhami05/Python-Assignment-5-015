import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("append_demo.txt", "w")
f.write("Original line\n")
f.close()
f = open("append_demo.txt", "a")
f.write("Appended line\n")
f.close()
f = open("append_demo.txt", "r")
print(f.read())
f.close()
