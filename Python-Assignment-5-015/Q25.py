import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("w_plus_demo.txt", "w+")
print(f.mode)
f.write("Hello w+ mode")
f.seek(0)
print(f.read())
f.close()
