# grading system
marks = 100
# 80 and 100 A
# 70 and 80 B
# 60 and 70 C
# 50 and 60 D
# Less than 50 Fail
# marks = 55
if marks >= 80 and marks <= 100:
    print('Grade A')
elif marks >= 70 and marks <=80:
    print('Grade B')
elif marks >= 60 and marks <= 70:
    print('Grade C')
elif marks >= 50 and marks <= 60:
    print('Grade D')
else:
    print('Grade A')
    
# 1. Take three inputs from a user, separately. Print the largest of the numbers.
# Hint: Determine what type of data is taken in as input.
num1 = int(input('num1: ')) # answers number 5 on millestone task
num2 = int(input('num2: '))
num3 = int(input('num3: '))
print(type(num1))
if num1 > num2 and num1 > num3:
    print(num1,'is the largest')
elif num2 > num1 and num2 > num3:
    print(num2,'is the largest')
else:
    print('the largest number is',num3)

# 2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,if 
# the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
temp = int(input('temp: '))
if temp > 30:
    print('The temperature is too high')
elif temp > 15:
    print('Normal Temperature')
else:
    print('Cold temperature')

# 3. Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print
# "Conditions not met"
x = int(input('Enter number for x: '))
y = int(input('Enter number for y: '))
if x >= 10 and x >= 20:
    if y > 100:
        print('Conditions met')
else:
    print('Conditions not met')

# 4. Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access
# granted", otherwise print "Access denied"
password = str(input('Enter password: '))
if password == 'secret123':
    print('Access granted')
else:
    print('Access denied')

# 5. Write a Python program that checks if a variable student_score is greater than 90. If true, check if the attendance is
# greater than 80. If both conditions are true, print "Excellent student", otherwise print "Good score, but attendance
# needs improvement"
student_score = int(input('Enter score: '))
if student_score >= 90:
    attendance = int(input('Enter attendance: '))
    if attendance >= 80:
        print('Excellent student')
    else:
        print('Good score, but attendance needs improvement')
else:
    print('Fail')