import secrets

print("Welcome to password generator")

chars='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()-_=+[]{};:,.<>/?`~|0123456789'

number = input("How many password needed:")
number =int(number)

length = input("Enter password Length :")
length = int(length)

print("\nhere is password")

for pwd in range(number):
    password =''
    for c in range(length):
        password += secrets.choice(chars)

    print(password)


