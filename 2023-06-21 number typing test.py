str_indicator = 0
input_temp = 0

def input_check():
    print("Type an integer greater than 0 into the space below.")
    input_flag = 0
    while input_flag == 0:
        input_temp = input()
        try:
            input_temp = int(input_temp)
            if input_temp > 0:
                input_flag = 1
            elif input_temp < 0:
                print("I'm just going to pretend that was positive.")
            else:
                print("Please input an integer other than 0.")
                print("Remember that anything less than 0.5 also rounds to 0.")
        except ValueError:
            print("There was an internal error in the program. Try again.")
    return input_temp

from random import randint

import time


print("[Number typing practice]")
print()
print("Instructions:")
print()
print("A number will appear, just type the same number below it.")
print("If your number matches, it will move on to the next one.")
print()
print("If it doesn't, then it will let you try again")
print("...but your accuracy will go down.")
print()

print("How long do you want the numbers to be?\n(This is the difficulty setting, given as a number of digits.)")

number_length = input_check()

# print("number length: " + str(number_length))

lower_bound = int(10**number_length/10)
upper_bound = int(10**number_length-1)

print()
print("[Note: the game starts right after you press enter for the next question, so get ready.]")
print()
print("How long do you want the game to be?\n(You will be typing that many numbers before you see your score.)")
permanent_game_length = input_check()

print()

continue_condition = "y"

# print("game length: " + str(game_length))
def gameplay_loop():
    game_length = permanent_game_length

    start_time = time.time()

    correct_answers = 0
    wrong_answers = 0

    # print("lower bound: " + str(lower_bound))
    # print("upper bound: " + str(upper_bound))

    print("Starting game")

    while game_length > 0:
        goal = int(randint(lower_bound,upper_bound))
        print(goal)
        user = int(input())
        while goal!=user:
            print("Try again.")
            wrong_answers = wrong_answers + 1
            print(goal)
            user = int(input())
        correct_answers = correct_answers + 1
        if game_length > 1:
            print()
            print(str(game_length-1) + " remaining")
        game_length = game_length - 1

    end_time = time.time()

    accuracy = 100*correct_answers / (correct_answers + wrong_answers)

    print()
    print("Congratulations! You finished the game with an accuracy of around")
    print(str(accuracy) + "%!")

    print()
    print("Difficulty: " + str(number_length) + ", Game length: " + str(correct_answers) + ", Mistakes: " + str(wrong_answers))
    print("Time taken: " + str(end_time - start_time) + " seconds")

gameplay_loop()

while True:
    print("Do you want to play again with the same settings? (y/n)")
    continue_condition = input()
    if continue_condition == "y" or continue_condition == "Y":
        gameplay_loop()
        continue
    elif continue_condition == "n" or continue_condition == "N":
        print("Ending this version of the game...")
        break
    else:
        print('(y/n) means that you type either "y" for "yes" or "n" for "no".')
