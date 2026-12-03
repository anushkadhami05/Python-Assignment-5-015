import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

f = open("sample.txt", "r")
words = f.read().split()
f.close()
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print("Longest word:", longest)
