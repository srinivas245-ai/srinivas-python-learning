#lists
skills = ['angular','python','typescript','javascript']

print('total skills',skills)
print('first skill',skills[0])
print('last skill',skills[-1])

skills.append('openAI')
print('skills after adding new technology',skills)
skills.remove('typescript')
print('skills after removing one item',skills)

print('total skills length',len(skills))

#dictionaries
engineer = {
    'name':'neelamraju srinivas',
    'experience':7,
    'current_salary':27,
    'target_salary':60,
    'skills':['angular','typescript','open ai','lang chain']
}

print('your name',engineer['name'])
print('your experience',engineer['experience'])
print('your current salary',engineer['current_salary'])
print('your targeting salary',engineer['target_salary'])
print('your skills',engineer['skills'])

engineer['experience'] = 7.5

print('your current experince',engineer['experience'])

def divide_number(a,b):
    try:
        result = a / b
        print('division of', a , 'and', b,'equal to', result)
    except ZeroDivisionError:
        print("can't divide by number zero")


divide_number(20,30)
divide_number(0,45)
divide_number(35,0)


