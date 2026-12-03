import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r+")
print(f.mode)
print(f.readline(), end="")
f.close()
