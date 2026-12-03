import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
content = f.read()
f.close()
upper = 0
lower = 0
for ch in content:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
