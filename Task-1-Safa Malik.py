my_tasks = []
num = int(input('Enter the number of tasks you want to enter: '))
var = 0
for i in range(num):
    task = input('Enter your task: ')
    my_tasks.append(task)

print('\nYour tasks for today are:')
for task in my_tasks:
    var += 1
    print(var, ':', task)
    
