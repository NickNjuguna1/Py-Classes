if 10>2:
    print('10 is greater')
else:
    print('10 is not greater')
if 10%2==0:
    print('even')
else:
    print('odd')
# # Find the largest of the two numbers
a = 15
b = 30
# # take age from input, check if age is greater than 18, display you are an adult, otherwise display you are young
if a>b:
    print('a is larger')
else:
    print('b is larger')

age = input('age: ')
age = int(age)
if age>18:
    print('You are an adult')
else:
    print('You are young')
# # Password Match
Password = '1234'
Confirm = 134
if Password==Confirm:
    print("It's a match")
else:
    print("It's not a match")
average_marks = 70
if (average_marks>50) and (average_marks<100):
    print('You have passed the class')
else:
    print('Fail')

average_marks= 70
if average_marks >= 70:
    print("A")
elif average_marks >= 60 and average_marks < 70:
    print("B")
elif average_marks >= 50 and average_marks < 60:
    print("C")
elif average_marks >= 40 and average_marks < 50:
    print("D")
else:
    print("E")
# write a program that takes users age as input
# if the age is 18 and above ,check if they have drivers license if they do we print you are eligible to drive
# if they dont have a drivers license print you are not eligible to drive
# otherwise you are too young to drive
age = int(input('Enter the age: '))
if age >= 18:
    license = input('Do you have a Driving License Yes/No: ').lower()
    if license == 'Yes':
        print('You are eligible to drive')
    else:
        print('You are not eligible to drive')
else: 
    print('You are too young to drive')
# Write a program that:
# = > Takes the user's credit score and annual income as input.
# =>If the credit score is above 700, check if the income is above 50,000:
# =>If both conditions are met, print "Loan approved."
# =>If only the credit score is high, print "Income requirement not met."
# =>If the credit score is below 700, print "Credit score too low."
credit_score = int(input('Enter the credit score: '))
annual_income = int(input('Enter your annual income: '))
if credit_score >= 700:
    if annual_income >= 50000:
        print('Loan Approved')
    else:
        print('Income requirement not met')
else: 
    print('Credit score too low')