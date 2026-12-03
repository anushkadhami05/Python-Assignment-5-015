import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

lines = ["First line\n", "Second line\n", "Third line\n"]
f = open("lines.txt", "w")
f.writelines(lines)
f.close()
print("Lines written")
