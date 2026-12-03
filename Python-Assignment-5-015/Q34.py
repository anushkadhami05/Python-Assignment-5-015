import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

word = input("Enter a word to count: ")
f = open("sample.txt", "r")
words = f.read().lower().split()
f.close()
print("Occurrences:", words.count(word.lower()))
