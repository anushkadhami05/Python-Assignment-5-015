import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

folder = "new_folder"
if not os.path.exists(folder):
    os.mkdir(folder)
    print("Directory created")
else:
    print("Directory already exists")
