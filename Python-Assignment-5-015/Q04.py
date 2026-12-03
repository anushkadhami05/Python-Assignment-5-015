import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
line = f.readline()
while line:
    print(line, end="")
    line = f.readline()
f.close()
