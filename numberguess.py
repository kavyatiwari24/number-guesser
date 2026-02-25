import random
def guess(a,x):
    n=int(input("Enter your Guess: "))
    if(n==a):
        print(f"Correct!You Guessed in {x+1} attempts")
    elif(n>a):
        print("Too high")
        guess(a,x+1)
    elif(n<a):
        print("Too low")
        guess(a,x+1)
a=random.randint(0,100)
x=0
guess(a,x)