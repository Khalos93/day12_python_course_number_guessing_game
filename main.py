from variables import ValidUserAnswer
from util import get_valid_user_input
from logic import play_guess_number_game

print("Welcome to 'Number Guessing Game..!")

while True:
    play_guess_number_game()
    play_game = get_valid_user_input("Would you like to play this game? Type 'Y', 'N'", ValidUserAnswer)
    if play_game == ValidUserAnswer.N.value:
        break






