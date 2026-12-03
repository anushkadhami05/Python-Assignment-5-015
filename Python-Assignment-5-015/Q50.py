import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

f = open("temp_demo.txt", "w")
f.write("Temporary data")
f.close()
f = open("temp_demo.txt", "r")
print(f.read())
f.close()
os.remove("temp_demo.txt")
print("File deleted:", not os.path.exists("temp_demo.txt"))
