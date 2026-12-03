import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

name = input("Enter file name to check: ")
if os.path.exists(name):
    print("File exists")
else:
    print("File does not exist")
