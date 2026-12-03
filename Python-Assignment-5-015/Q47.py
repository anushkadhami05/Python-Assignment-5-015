import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

path = input("Enter a path: ")
if os.path.isfile(path):
    print("It is a file")
elif os.path.isdir(path):
    print("It is a directory")
else:
    print("Path does not exist")
