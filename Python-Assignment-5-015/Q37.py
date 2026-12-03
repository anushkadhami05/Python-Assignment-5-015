import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

ch = input("Enter a starting character: ")
f = open("sample.txt", "r")
for line in f:
    if line.startswith(ch):
        print(line, end="")
f.close()
