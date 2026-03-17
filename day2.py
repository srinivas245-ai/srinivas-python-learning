def greet(name):
    print('hello',name)

def add_numbers(a,b):
    result = a+b
    print('addition of two numbers',result)

def calculate_target(current,target):    
    difference = target - current
    print('you need', difference, 'LPA more to achieve your target')

greet('neelamraju srinivas')
add_numbers(7685,928394)
calculate_target(27,60)

def check_salary(salary):
    if salary > 50:
        print('you reached your target')
    elif salary > 40:
        print('good, keep going')
    else:
        print('keep learning, you will get there soon')

check_salary(27)
check_salary(45)
check_salary(60)

def print_goals():
    goals = ['learn python','learn openAI API','build chat bot','get 60 LPA dream job']
    for goal in goals:
        print(goal)

print_goals()


