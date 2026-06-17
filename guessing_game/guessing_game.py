import random

secret = random.randint(1,20)
for attempt in range(5):
    print(f"Try{attempt+ 1} of 5")
    guessNumber=int(input("Enter a guess from 1 to 20: "))
    if guessNumber > secret:
        print("Too High")
    elif guessNumber < secret:
        print("Too Low")
    elif guessNumber==secret:
        print("Correct!")
        break
else:
    print (f"Game over, the secret number is: {secret}")