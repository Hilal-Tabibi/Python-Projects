######### SCOPE ######
# enemies = 1

# def incresae_enemies():
#     enemies = 2
#     print(f"enemies inside function: {enemies}")

# incresae_enemies()
# print(f"enemies outside function: {enemies}")


#NO BLOCK SCOPE
# game_level = 3

# enemies = ["zombies","skeletons","Alien"]
# if game_level < 5:
#     new_enemy = enemies[0]

# print(new_enemy)


#MODIFYING GLOBAL SCOPE
# enemies = 1


# def incresae_enemies():
    # global enemies 
    # enemies += 1
    # print(f"enemies inside function: {enemies}")
# 
# incresae_enemies()
# print(f"enemies outside the function {enemies}")

# enemies = 1

# def increase_enemies():
    # print(f"enemies inside the function {enemies}")
    # return enemies + 1
# 
# enemies = increase_enemies()
# print(f"enemies outside the function {enemies}")

#GLOBAL CONSTANTS
# PI = 3.14159
# URL = "https://www.google.com"
# TWITTER_HANDLE = "@hilal_Tabibi"

# def calc():
#     PI
#     print(PI)

# calc()

#NUMBER GUESSING GAME:
import random
print("Welcome to the number guessing game!")
print("I am thinking of a number between 1 and 100.")
difficulty = input("choose a difficulty 'easy' or 'hard: ")
random_number = random.randint(1,100)

attempts = 10
if difficulty == "hard":
    attempts = 5
print(f"you have {attempts} attempts remaining to guess the number")
prompt = "make a guess: "

is_game_over = False
while not is_game_over:
    guess = int(input(prompt))
    prompt = "guess again: "
    if guess == random_number:
        print("you win")
        is_game_over = True
    else:
        if guess < random_number:
            print("too low")
        else:
            print("too high")
        attempts -=1
        if attempts == 0:
            print(f"you have run out of guesses the number was {random_number}")
            is_game_over = True
        else:
            print(f"you have {attempts} attempts left")  



