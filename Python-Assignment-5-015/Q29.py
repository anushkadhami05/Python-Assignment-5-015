import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pos = int(input("Enter file pointer position: "))
f = open("sample.txt", "r")
f.seek(pos)
print(f.read())
f.close()
