import random
import os


os.system("touch file.txt" )


binary = [1, 0]
runs = 0


while (runs < 60):
    i = 0
    byte = [0, 0, 0, 0, 0, 0, 0, 0]

    while i < len(byte):
        byte[i] = random.choice(binary)
        i = i + 1

    byte = str(byte).strip("[]")
    byte = byte.replace(", ", "")
    
    #print(byte)
    
    with open("file.txt", "a") as f:
        f.write(byte + " ")
    
    runs = runs + 1

os.system("cat file.txt")
os.system("rm file.txt")
