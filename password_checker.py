import re

password = input("Enter Password: ")

length = len(password) >= 8
uppercase = bool(re.search(r"[A-Z]", password))
lowercase = bool(re.search(r"[a-z]", password))
digit = bool(re.search(r"\d", password))
special = bool(re.search(r"[!@#$%^&*]", password))

score = sum([length, uppercase, lowercase, digit, special])

print("\nPassword Analysis")
print("----------------------")
print("Length >= 8 :", length)
print("Uppercase   :", uppercase)
print("Lowercase   :", lowercase)
print("Number      :", digit)
print("Special Char:", special)

if score <= 2:
    print("\nStrength: WEAK")
elif score <= 4:
    print("\nStrength: MEDIUM")
else:
    print("\nStrength: STRONG")


