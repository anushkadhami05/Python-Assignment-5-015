import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
f.seek(7)
print("Position:", f.tell())
print(f.read(10))
f.seek(0)
print("Position:", f.tell())
f.close()
