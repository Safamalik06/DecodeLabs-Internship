total = 0
while True:
    expense = int(input('Enter your expense (enter 0 to quit.): '))
    if expense == 0:
        break
    elif expense != 0:
        if 0 < expense:
            total = total + expense
        else:
            print('Invalid input!')
    else:
        print('Invalid input!')

print('Your Total is: ', total)
