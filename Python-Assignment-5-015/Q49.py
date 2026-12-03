import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

f = open("first_name.txt", "w")
f.write("Content of the renamed file")
f.close()
os.rename("first_name.txt", "second_name.txt")
f = open("second_name.txt", "r")
print(f.read())
f.close()
