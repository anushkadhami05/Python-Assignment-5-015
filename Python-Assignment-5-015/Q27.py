import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
print("Initial position:", f.tell())
f.read(15)
print("Position after reading 15 characters:", f.tell())
f.close()
