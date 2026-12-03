import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("append_mode_demo.txt", "a")
print(f.mode)
f.write("Line added in a mode\n")
f.close()
