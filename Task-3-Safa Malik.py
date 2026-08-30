import random
len = int(input('Enter your desired password length: '))
characters = 'aAbBcCdeEfgGhHiIjklmMnopqQrstTuvwxyz1234567890'
password = ''
for i in range(len):
    char = random.choice(characters)
    password = password + char

print('Your password is: ', password)

