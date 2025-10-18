import random
from variables import ValidUserMode
from util import get_valid_user_input, get_valid_user_guess, compare_guess


def play_guess_number_game():
    attempt: int = -200
    difficulty_mode = get_valid_user_input("Type 'easy' or 'hard' to choose the difficulty level:", ValidUserMode)
    target_number: int = -100
    user_guessed_number: int = -200

    if difficulty_mode == ValidUserMode.EASY.value:
        attempt = 10
    else:
        attempt = 5

    target_number = random.randint(0, 100)
    print("i am thinking of a number between 0 and 100 ;)")
    print(f"you have {attempt} attempts to guess right.")

    while attempt > 0 and user_guessed_number != target_number:
        user_guessed_number = get_valid_user_guess("Guess the number: ")
        comparison_of_the_2_numbers = compare_guess(user_guessed_number, target_number)
        if comparison_of_the_2_numbers  == 0:
            print(f"Congratulation.! You Guess the right number: {target_number} == {user_guessed_number}!")
        else:
            if comparison_of_the_2_numbers == 1:
                print('Your guess is too HIGH..!')
            elif comparison_of_the_2_numbers == -1:
                print("Your guess is too LOW..!")

            attempt -= 1
            print(f"Attempts left: {attempt}")
