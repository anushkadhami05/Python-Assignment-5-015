import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os
import time

name = "sample.txt"
print("Name:", os.path.basename(name))
print("Full path:", os.path.abspath(name))
print("Size in bytes:", os.path.getsize(name))
print("Last modified:", time.ctime(os.path.getmtime(name)))
print("Extension:", os.path.splitext(name)[1])
