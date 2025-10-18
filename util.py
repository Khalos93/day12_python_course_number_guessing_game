from enum import Enum


def get_valid_user_input(sentence: str, valid_option: Enum) -> str:
    while True:
        user_input = input(sentence).lower()
        if user_input in valid_option:
            return user_input
        else:
            print('Invalid input..!')


def get_valid_user_guess(sentence: str) -> int:
    while True:
        try:
            return int(input(sentence))
        except ValueError:
            print("Invalid input.!")


def compare_guess(user_attempt: int, computer_number: int) -> int:
    if user_attempt == computer_number:
        return 0
    elif user_attempt > computer_number:
        return 1
    elif user_attempt < computer_number:
        return -1
