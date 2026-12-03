import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
content = f.read()
f.close()
digits = 0
special = 0
for ch in content:
    if ch.isdigit():
        digits += 1
    elif not ch.isalpha() and not ch.isspace():
        special += 1
print("Digits:", digits)
print("Special characters:", special)
