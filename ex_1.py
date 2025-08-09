import random
def number_guessing_game():
    print("Welcome to number guessing game")
    print("I'm thinking of a number between 1 & 100")
    ramdom_no = random.randint(1, 100)
    difficulty = input("choose difficulty level type 'easy' or 'hard':  ")
    if difficulty == "easy":
        level = 10
    else:
        level = 5
    keep_looping = True
    while keep_looping:
        print(f"you have {level} attempt remaining to guess the number")
        guess = int(input("Make a guess:  "))
        if guess == ramdom_no:
            keep_looping = False
            print(f"you got it the number was {guess}")
        elif guess > ramdom_no:
            print("to high ")
            print("guess again")
        elif guess < ramdom_no:
            print("to low ")
            print("guess again")
        level -= 1
        if level == 0:
            keep_looping = False
            print(f"you have {level} attempt remaining to guess the number")
            print("You've run out of guess you lose")
    if input("do you want to play again type 'y' for yes and type 'n' foe no:  ") == "y":
        number_guessing_game()


number_guessing_game()

