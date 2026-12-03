import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
content = f.read().lower()
f.close()
count = 0
for ch in content:
    if ch in "aeiou":
        count += 1
print("Number of vowels:", count)
