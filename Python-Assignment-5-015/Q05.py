import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
lines = f.readlines()
print(lines)
for line in lines:
    print(line, end="")
f.close()
