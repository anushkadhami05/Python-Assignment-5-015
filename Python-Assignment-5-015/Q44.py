import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

f = open("delete_me.txt", "w")
f.write("This file will be deleted")
f.close()
print("Exists before delete:", os.path.exists("delete_me.txt"))
os.remove("delete_me.txt")
print("Exists after delete:", os.path.exists("delete_me.txt"))
