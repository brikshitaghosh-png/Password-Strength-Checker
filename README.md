# Password Strength Checker

A small Python tool that checks a password against a basic password policy and a list of common passwords, then gives a score out of 6, a rating (WEAK / MEDIUM / STRONG) and tips.

## Requirements
- Python 3.10 or newer (no extra libraries)

## How to run
1. Put `password_checker.py` and `common_passwords.txt` in the same folder.
2. Open a terminal in that folder and run: `python password_checker.py`
3. Type a password (it stays hidden), read the result, then type `y` to check another or `n` to quit.

## Notes
- Passwords are never printed or saved.
- If `common_passwords.txt` is missing the program shows an error and stops.
