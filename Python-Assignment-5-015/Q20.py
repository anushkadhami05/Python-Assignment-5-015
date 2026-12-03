import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("numbers.txt", "w")
for i in range(1, 101):
    f.write(str(i) + "\n")
f.close()
print("Numbers saved")
