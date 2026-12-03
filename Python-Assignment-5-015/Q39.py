import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
content = f.read()
f.close()
out = open("reversed.txt", "w")
out.write(content[::-1])
out.close()
print("Reversed content saved to reversed.txt")
