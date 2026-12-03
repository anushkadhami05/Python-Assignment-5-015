import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
content = f.read()
f.close()
out = open("uppercase.txt", "w")
out.write(content.upper())
out.close()
print("Converted and saved to uppercase.txt")
