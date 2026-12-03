import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
content = f.read()
print("Total words:", len(content.split()))
f.close()
