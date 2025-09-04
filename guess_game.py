import random as rnd
num=rnd.randint(1,30)
for i in range (1,100):
    a=input("Do you want to play a game? (yes/no): ")
    if(a=="yes"):
        print("Welcome to the Number Guessing Game!")
        points=0
        for i in range (1,11):
            n=int(input("guess a number between 1 and 30: "))
            if (n==num):
                print("Congratulations! You guessed the number.")
                points+=5
                break
            else:
                print("Sorry, try again.")
                points-=1
            if(i>4):
                if(n>num):
                    print("Your guess is too high.")
                else:
                    print("Your guess is too low.")
                if(i==6):
                    if(num%2==0):
                        print("Hint: The number is even.")
                    else:
                        print("Hint: The number is odd.")
        if (n!=num):
            print("Game Over! The number was:", num)
            print("your points :",points)
    if(a=="no"):
        break        
