import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
lines = f.readlines()
print("Total lines:", len(lines))
f.close()
