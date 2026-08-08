import os
import random



fate = random.randint(1, 10)
# print(fate) for debugging

print("Do you want to taste your luck?\n")

user_input = int(input("value between 1 and 10: "))
for file in os.listdir():
    if file == "passwords.txt" and fate == user_input:
        os.remove("passwords.txt")
        print("unlucky... passwords deleted. ")
        exit()
    else:
        print(fate)
        exit()
        
