import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

f = open("old_name.txt", "w")
f.write("Rename demo")
f.close()
os.rename("old_name.txt", "new_name.txt")
print("File renamed")
print(os.path.exists("new_name.txt"))
