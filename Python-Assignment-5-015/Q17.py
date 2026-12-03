import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

src = open("sample.txt", "r")
dest = open("copy_of_sample.txt", "w")
dest.write(src.read())
src.close()
dest.close()
print("File copied")
