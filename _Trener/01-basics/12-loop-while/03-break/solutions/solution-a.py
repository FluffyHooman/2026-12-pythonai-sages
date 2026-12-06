while True:
    guess = int(input('\nGuess the hidden number between 1 and 9: '))

    if guess == HIDDEN_NUMBER:
        print('Congratulations! You have guessed the number.')
        break
    elif guess > HIDDEN_NUMBER:
        print('Too high! Try again.')
    elif guess < HIDDEN_NUMBER:
        print('Too low! Try again.')