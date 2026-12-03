import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("write_demo.txt", "w")
print(f.mode)
f.write("Data written in w mode")
f.close()
