import re

valid_username = []
invalid_username = {}

def string_is_longer_than_5(user):
    if len(user) < 5:
        return "Username must be above 5 characters"

def contains_number(user):
    if not re.search(r'\d', user):
        return "Username must contain at least one number"

def contains_space(user):
    if " " in user:
        return "Username must not contain space"

def starts_with_a_number(user):
    if user[0].isdigit():
        return "Username cannot start with numbers"

def validate(user):
    errors = []

    for check in (
        string_is_longer_than_5,
        contains_number,
        contains_space,
        starts_with_a_number
    ):
        msg = check(user)
        if msg:
            errors.append(msg)

    if errors:
        invalid_username[user] = errors
    else:
        valid_username.append(user)

print("Username Validator\n")

x = 0

while x < 2:
    user = input("Enter your Username: ").strip()
    validate(user)
    x += 1

for user in valid_username:
    print(f"{user} -> VALID")

for user, errors in invalid_username.items():
    print(f"{user} -> INVALID")
    for error in errors:
        print(f"  - {error}")

