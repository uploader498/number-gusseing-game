# number guessing game


import random
n = int(input("set numbers limit :"))
i = random.randint(0,n)

print("Number is choosen")

b = int(input("Enter your number :"))
f = 0
    

while b != i:
    f += 1
    if( b > i):
        print("No. you choose is greator")
        b = int(input("Enter your number again :"))
    else:
        print("No. you choose is smaller")
        b = int(input("Enter your number again :"))
    
    

print("you gussed it right")
print(f"the number of turns in which you gussed right number is :{f}")



    




