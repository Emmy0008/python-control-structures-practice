# guessLoop=int(input('A guessed number from 1 to 100: '))
for guessLoop in range(1, 101):
    if guessLoop %3==0 and guessLoop %5==0:
        print("FizzBuzz")
    elif guessLoop %3==0:
        print("Fizz")
    elif guessLoop %5==0:
        print("Buzz")
    else:
        print(guessLoop)