import unicodedata

COMMON_PASSWORDS = {
    "password", "password1", "12345678", "123456789",
    "iloveyou", "welcome1", "admin123", "qwerty123",
    "letmein123", "trustno1"
}

password = input("Enter your password: ")
length = len(password)

if length < 8:
    print("FAIL")
else:
    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_symbol = any(unicodedata.category(char).startswith(("P", "S")) for char in password)
    is_common = password.lower() in COMMON_PASSWORDS

    score = sum([has_digit, has_upper, has_symbol])

    if score == 3:
        strength = "STRONG"
    elif score == 2:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    if is_common:
        strength = "WEAK"

    print(strength)
