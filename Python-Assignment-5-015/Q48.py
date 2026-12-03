import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import os

print(os.path.exists("sample.txt"))
print(os.path.getsize("sample.txt"), "bytes")
