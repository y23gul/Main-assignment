from random import randint

n = randint(1,100)

print("An integer between 1 and 100 has been selected at random. You shall recieve 5 attempts to guess it before you lose.")
guess = int(input("Your guess: "))

while guess != n:
    if guess > n:
        print("The integer you've guessed is too high.")
    if guess < n:
        print ("The integer you've guessed is too low.")
    if guess == n:
        print("Correct! Well done.")
        break
    g2 = int(input("Guess 2: "))
    if g2 > n:
        print("The integer you've guessed is too high.")
    if g2 < n:
        print("The integer you've guessed is too low.")
    if g2 == n:
        print("Correct! Well done.")
        break
    g3 = int(input("Guess 3: "))
    if g3 > n:
        print("The integer you've guessed is too high.")
    if g3 < n:
        print("The integer you've guessed is too low.")
    if g3 == n:
        print("Correct! Well done.")
        break
    g4 = int(input("Guess 4: "))
    if g4 > n:
        print("The integer you've guessed is too high.")
    if g4 < n:
        print("The integer you've guessed is too low.")
    if g4 == n:
        print("Correct! Well done.")
        break
    g5 = int(input("Guess 5: "))   
    if g5 > n:
        print("The integer you've guessed is too high. You lose.")
    if g5 < n:
        print("The integer you've guessed is too low. You lose.")
    if g5 == n:
        print("Correct! Well done.")
        break
    print(f"The correct integer was {n}")
    break
