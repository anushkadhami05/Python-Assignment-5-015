import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
print("Closed before close():", f.closed)
f.close()
print("Closed after close():", f.closed)
