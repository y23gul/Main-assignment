from random import randint

n = randint(1,100)

print("An integer between 1 and 100 has been selected at random. You shall recieve 5 attempts to guess it before you lose.")
    
for attempt in range(1, 6):
    guess = int(input(f"Attempt {attempt}/5. Your guess: "))
    if guess > n:
        print("The integer you've guessed is too high.")
    elif guess < n:
        print("The integer you've guessed is too low.")
    else:
        print("Correct! Well done.")
        break
