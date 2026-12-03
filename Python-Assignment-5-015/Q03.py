import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
print(f.read(10))
f.close()
