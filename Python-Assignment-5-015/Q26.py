import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("a_plus_demo.txt", "a+")
print(f.mode)
f.write("Hello a+ mode\n")
f.seek(0)
print(f.read())
f.close()
