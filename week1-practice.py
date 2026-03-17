aboutMe = {
    "fullname" : 'neelamraju srinivas',
    "age" : 29,
    "city" : 'hyderabad',
    "current_salary" : 27,
    "target_salary" :60,
    "experience" : 7,
    "tecnologies" : ['python','open AI', 'langchian','rag','react']
}



print('my name is', aboutMe['fullname'])
print('my age is',aboutMe['age'],'old')
print('i live in', aboutMe['city'])
print('my current salary',aboutMe['current_salary'])
print('i am targetting for best salary which is', aboutMe['target_salary'])

def calculate_hike(cSalary,tSalary):
    hike = tSalary - cSalary
    hikeInPercentage = (hike/cSalary) * 100
    print('hike',hike)
    print('hike in percentage',hikeInPercentage,'%')

calculate_hike(aboutMe['current_salary'],aboutMe['target_salary'])

def check_experience(exp):
    if exp < 3:
        print('you are junior enginner')
    elif exp > 3 and exp < 6:
        print('you are mid level engineer')
    else:
        print('you are senior engineer')

check_experience(aboutMe['experience'])

for index,tech in enumerate(aboutMe['tecnologies'],1) :
    print(index,tech,'is my target skill')