# write a program that takes users age as input # page 54
# if the age is 18 and above ,check if they have drivers license if they do we print you are eligible to drive
# if they dont have a drivers license print you are not eligible to drive
# otherwise you are too young to drive
age = input('Enter your age: ')
age = int(age)
if age >= 18:
    license = input('Do you have a Driving License Yes/No: ').lower()
    if license == 'yes':
        print('You are eligible to drive')
    else:
        print('You are not eligible to drive')
else:
    print('You are young to drive')
# Write a program that:
# = > Takes the user's credit score and annual income as input.
# =>If the credit score is above 700, check if the income is above 50,000:
# =>If both conditions are met, print "Loan approved."
# =>If only the credit score is high, print "Income requirement not met."
# =>If the credit score is below 700, print "Credit score too low."
credit_score = input('Enter your credit score: ')
annual_income = input('Enter your annual income: ')
credit_score = int(credit_score)
annual_income = int(annual_income)
if credit_score >= 700:
    if annual_income >= 50000:
        print('Loan Approved')
    else:
        print('Income requirement not met')
else:
    print('Credit Score too low')

# END OF PAGE 54 OF THE GOOGLE DRIVE DOCUMENT
# START OF PAGE 55

# Take three inputs from a user, separately. Print the largest of the numbers.
# Hint: Determine what type of data is taken in as input.
# num1 = int(input('Enter number: '))
# num2 = int(input('Enter number: '))
# num3 = int(input('Enter number: '))
# if num1>num2 and num1>num3:
#     print('The largest number is', num1)
# elif num2>num1 and num2>num3:
#     print('The largest number is', num2)
# else:
#     print('The largest number is', num3)
# Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,if
# the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
temp = int(input('Enter the temperature: '))
if temp > 30:
    print('The Temperature is too high')
elif temp > 15:
    print('Normal Temperature')
else:
    print('Cold Temperature')

# Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print
# "Conditions not met"
x = 10
y = 100 
if x >= 10 and x <= 20 and y >= 100:
    print('Conditions met')
else:
    print('Conditions not met')

# Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access
# granted", otherwise print "Access denied"
password = input('Enter your password: ')
if password == 'secret123':
    print('Access Granted')
else:
    print('Access Denied')
# Write a Python program that checks if a variable student_score is greater than 90. If true, check if the attendance is
# greater than 80. If both conditions are true, print "Excellent student", otherwise print "Good score, but attendance
#  needs improvement"
student_score = int(input('Enter the student score: '))
if student_score >= 90:
    attendance = int(input('Enter the attendance: '))
    if attendance >= 80:
        print('Excellent Student')
    else:
        print('Good Score, but attendance needs improvement')
else:
    print('Pull up your socks')

# PAGE 56

# Write a program that:
# Takes a transaction amount and account type ("Standard" or "Premium") as input.
# If the account type is "Standard":
# Check if the amount is above 500:
# If it is, print "Transaction exceeds the limit for Standard accounts."
# If not, print "Transaction approved."
# If the account type is "Premium":
# Check if the amount is above 1,000:
# If it is, print "Transaction exceeds the limit for Premium accounts."
# If not, print "Transaction approved."
transaction_amount = int(input('Enter amount: '))
account_type = (input('Enter account type Standard/Premium: ')).lower()
if account_type == 'standard':
    if transaction_amount >= 500:
        print('Transaction exceeds the limit for Standard Accounts')
    else:
        print('Transaction Approved')
if account_type == 'premium':
    if transaction_amount >= 1000:
        print('Transaction exceeds the limit for Premium Accounts')
    else:
        print('Transaction Approved')

# END OF PAGE 56

# START OF PAGE 57
# Assume start_date = '2024-01-01' and end_date = '2024-12-31'. Write a conditional statement that checks:
# If start_date comes before end_date, print "Valid period",
# If start_date is after end_date, print "Invalid period".
# If both dates are the same, print "One-day period".
start_date = '2024-01-01'
end_date = '2024-12-31'
if start_date < end_date:
    print('Valid Period')
elif start_date > end_date:
    print('Invalid Period')
else:
    print('One-day Period')

# Given two strings str1 and str2, write a conditional statement thatchecks:
# If str1 is longer than str2, print "str1 is longer".
# If str2 is longer than str1, print "str2 is longer".
# If both have equal length, print "Both are of equal length".
str1 = input('Enter string 1: ')
str2 = input('Enter string 2: ')
if len(str1) > len(str2):
    print(str1,'is longer')
elif len(str2) > len(str1):
    print(str2,'is longer')
else: 
    print('Both have equal length')

# END OF PAGE 57

# START OF PAGE 58
# # Given a list valid_ids = [101, 102, 103] and a variable user_id = 105, write a conditional statement that:
# Prints "Access Granted" if user_id is in valid_ids.
# Prints "Access Denied" if user_id is not in valid_ids.
valid_ids = [101, 102, 103]
user_id = 105
if user_id in valid_ids:
    print('Access Granted')
else:
    print('Access Denied')

# Given a variable value that could be of any type, write a conditional statement that:
# Prints "String Detected" if value is a string.
# Prints "Integer Detected" if value is an integer.
# Prints "Unknown Type" for any other type.
value = input('Enter your value: ')
if type(value) == str:
    print('Strings Detected')
elif type(value) == int:
    print('Integer Detected')
else:
    print('Unknown Type')

# Given x = 7 and y = 14, write nested conditional statements that print:
# "x and y are both even" if both x and y are even numbers.
# "Only y is even" if only y is even.
# "Neither x nor y are even" if both are odd.
x = 7
y = 14
if x % 2 == 0:
    if y % 2 == 0:
        print( x,'and',y,'are both even')
    else: 
        print(x, 'is only even' )
else:
    if y % 2 == 0:
        print(y,'is only even')
    else:
        print('Neither',x,'nor',y,'are even')