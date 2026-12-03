import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

text = input("Enter text to store in file: ")
f = open("user_text.txt", "w")
f.write(text)
f.close()
print("Text saved")
