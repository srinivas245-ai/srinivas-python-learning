#reading a file
file = open('mytextfile.txt','r')
content = file.read()
file.close()
print(content)

#writing a file
file = open('output.txt','w')
file.write('i am neelamraju srinivas\n')
file.write('i am becoming AI Engineer\n')
file.write('my target salary is 60LPA')
file.close()

print('content written successfully')

with open('output.txt','r') as file:
    content = file.read()
    print(content)
