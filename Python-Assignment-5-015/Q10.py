import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
lines = f.readlines()
f.close()
for line in reversed(lines):
    print(line, end="")
print()
