import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

word = input("Enter a word to search: ")
f = open("sample.txt", "r")
for line in f:
    if word in line:
        print(line, end="")
f.close()
