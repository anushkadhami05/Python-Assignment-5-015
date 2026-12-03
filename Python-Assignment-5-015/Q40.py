import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f1 = open("sample.txt", "r")
f2 = open("sample2.txt", "r")
out = open("merged.txt", "w")
out.write(f1.read())
out.write("\n")
out.write(f2.read())
f1.close()
f2.close()
out.close()
print("Files merged into merged.txt")
