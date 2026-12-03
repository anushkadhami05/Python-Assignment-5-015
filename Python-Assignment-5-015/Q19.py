import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

n = int(input("Enter a number: "))
f = open("table.txt", "w")
for i in range(1, 11):
    f.write(f"{n} x {i} = {n * i}\n")
f.close()
print("Table saved")
