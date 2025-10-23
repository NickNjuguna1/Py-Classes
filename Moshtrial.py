# weight = input('weight: ')
# print(weight)
# Kg or Lbs = input('(K)g or (L)bs: ')
# print(weight)

# def greet(first_name, second_name):
#     print(f'Hi there {first_name} {second_name}')
#     print('Welcome Abord')


# greet('Nick','Irungu')
# greet('Francisca', 'Meke')

# Write a program that takes the email and password as input from a user and checks
# if they are equal to “admin@mail.com” and password is “Admin@123” , if so then
# print “Login is Successful” and if not print “Invalid username or password”. ONLY
# accept 3 tries after which it notifies you that you have been blocked.

# Using Function
# Write a python program that takes from a user 5 inputs (maths, eng, swa,
# sci, sos).
# Create a function that calculates the total marks another the average marks,then a functions that 
# finds the grade according to the table below.
# Use the value from total to get the average and average to find the grade.
# A > 79 , B - 60 to 79, C - 59 to 49, D - 40 to 49, E - less 40
# Maths = int(input('Enter marks: '))
# Eng = int(input('Enter marks: '))
# Swa = int(input('Enter marks: '))
# Sci = int(input('Enter marks: '))
# Sos = int(input('Enter marks: '))
# def marks():
#     total_marks = int(Maths + Eng + Swa + Sci + Sos)
#     return total_marks

# total = marks()
# print(total)

# def average():
#     average_marks = total / 5
#     return average_marks

# ave = average()
# print(ave)

# def grade(a): 
#     if a >= 79:
#         result = 'A'
#     elif a >= 60 and a <= 79:
#         result = 'B'
#     elif a >= 49 and a <= 59:
#         result = 'C'
#     elif a >= 40 and a <= 49:
#         result = 'D'
#     else:
#         result = 'E'
#     return result
    
# final_grade = grade(ave)
# print(final_grade)

# Create a class called Payroll whose major task is to calculate an individual’s Net Salary by getting 
# the inputs basic salary and benefits. Create 5 different class methods which will calculate the payee, 
# nhif_deductions, nhdf_deductions, nssf_deductions, gross_salary and net_salary. 
# NB: Use KRA, NpHIF and NSSF values provided in the links above.

class Payroll:
    def __init__(self,basic_salary, benefits):
        self.basic_salary = basic_salary
        self.benefits = benefits

    def calc_gross(self):
        

class NHIF:
    def __init__(self, amount):
        self.amount = self.amount - amount
    if 
        




class Payee:
    def __init__(self, amount):
        self.amount = amount
    


basic_salary = int(input('Enter the basic salary: '))
benefits = int(input('Enter the benefits: '))