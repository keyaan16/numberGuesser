import random
num = random.randint(1,10)
guess = -10
while guess!= num:
    guess = int(input("Enter a number from 1 - 10 "))
    if guess == num:
        print("You got it!")
    else:
        print("Aww man! Try again! ")
        
