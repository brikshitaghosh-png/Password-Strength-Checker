# password_checker.py
# Password Strength Checker - Unit 01 project
# Checks a password against our password policy and a list of
# common passwords, then gives it a score and some tips.

import sys
from getpass import getpass

COMMON_LIST_FILE = "common_passwords.txt"
MIN_LENGTH = 8
GOOD_LENGTH = 12
MAX_LENGTH = 64
SYMBOLS = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"


def load_common_passwords(file_name):
    """Read the list of common passwords into a set (one per line)."""
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            return {line.strip().lower() for line in file if line.strip()}
    except FileNotFoundError:
        print(f"ERROR: could not find '{file_name}'.")
        print("Put the common passwords file in the same folder and try again.")
        sys.exit(1)


def is_valid_input(password):
    """Basic input checks before we try to score the password."""
    if password == "":
        print("You didn't type anything. Please enter a password.")
        return False
    if len(password) > MAX_LENGTH:
        print(f"Password is too long (max {MAX_LENGTH} characters).")
        return False
    return True


def check_password(password, common_passwords):
    """Work out a score out of 6 and a list of tips for the user."""
    tips = []

    # common passwords fail straight away, it doesn't matter how 'complex' they look
    if password.lower() in common_passwords:
        return 0, ["This is on the common passwords list - attackers will guess it first!"]

    score = 0
    if len(password) >= GOOD_LENGTH:
        score += 2
    elif len(password) >= MIN_LENGTH:
        score += 1
        tips.append(f"Try making it at least {GOOD_LENGTH} characters long.")
    else:
        tips.append(f"Too short - it must be at least {MIN_LENGTH} characters.")

    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_symbol = any(ch in SYMBOLS for ch in password)

    for found, tip in [(has_upper, "Add an UPPERCASE letter."),
                       (has_lower, "Add a lowercase letter."),
                       (has_digit, "Add a number."),
                       (has_symbol, "Add a symbol like ! or -")]:
        if found:
            score += 1
        else:
            tips.append(tip)

    return score, tips


def get_rating(score):
    if score <= 2:
        return "WEAK"
    elif score <= 4:
        return "MEDIUM"
    return "STRONG"


def main():
    print("===== PASSWORD STRENGTH CHECKER =====")
    common_passwords = load_common_passwords(COMMON_LIST_FILE)
    print(f"Loaded {len(common_passwords)} common passwords.\n")

    while True:
        password = getpass("Enter a password to check (hidden): ")

        if is_valid_input(password):
            score, tips = check_password(password, common_passwords)
            print(f"Length: {len(password)} characters")
            print(f"Score: {score}/6  ->  {get_rating(score)}")
            if tips:
                print("Tips:")
                for tip in tips:
                    print(f"  - {tip}")
            else:
                print("Nice one, this password meets the policy.")

        again = input("\nCheck another one? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
