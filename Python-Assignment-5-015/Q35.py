import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

word = input("Enter a word to search: ")
f = open("sample.txt", "r")
content = f.read().lower()
f.close()
if word.lower() in content:
    print("Word exists in the file")
else:
    print("Word does not exist in the file")
