# class Student:
#     # attributes() 
#     def __init__(self,name,age,grade,gender):
#         self.name = name
#         self.age = age
#         self.grade = grade
#         self.gender = gender
#     def display_student_details(self,form):
#         return f'Name {self.name},age: {self.age}, grade: {self.grade},Gender,:{self.gender} form:{form}'

#     # check if student is an adult
#     def is_adult(self):
#         if self.age >= 18:
#             res = 'Adult'
#         else:
#             res = 'Minor'
#         return res

#     # update Grade
#     def update_grade(self, new_grade):
#         self.grade = new_grade
#         return f'Name:{self.name}, age:{self.age}, grade:{self.grade}, Gender:{self.gender}'


#     # birthday (self) returns happy birthday, name and you are now age years old

# # creating objects
# student1 = Student('Alex',20,'B','Male')
# student2 = Student('Alice',15,'A','Female')

# print(student1.display_student_details(2))
# print(student1.is_adult())
# print(student2.is_adult())
# print(student1.update_grade('A'))

# # Create a Library Book Class
# # Requirements:
# # The class should have attributes:
# # title,author,year, available (True/False to show if the book is available for borrowing).
# # Add methods:
# # display_details() → Show book info.
# # borrow_book() → If available, mark as borrowed and return a message. If not available, 
# # say "Book already borrowed."
# # return_book() → Mark as available again.
# # is_old_book() → Return True if the book is older than 20 years.
# # =>create 2 objects
# from datetime import datetime
# class Library:
#     def __init__(self,title,author,year,available):
#         self.title = title
#         self.author = author
#         self.year = year
#         self.available = available
#     def borrow_book(self):
#         if self.available:
#             self.available = False
#             message = f'{self.title} Book Borrowed'
#         else:
#             message = f'{self.title} Book not available'
#         return message
#     def is_old_book(self):
#         today = datetime.now()
#         current_year = today.year
#         self.year = int(self.year)
#         age = current_year - self.year
#         if age > 20:
#             message = f'{self.title} Book is old' 
#         else:
#             message = f'{self.title} Book is not old'
#         return message  
#     def return_book(self):
#         self.available = True 

#     def display_details(self):
#         return f'book title: {self.title}, author: {self.author}, year: {self.year}, available: {self.available}'

# book1 = Library('Vampire Diaries','Mike', '2000', True)
# print('book info',book1.display_details())
# print('Book info after borrowing', book1.display_details())
# Book_library = Library('Project Management', 'Matthew Batchelor', 2010, 'Available')
# book1.return_book()
# print('Book info after returning', book1.display_details())
# print(book1.is_old_book())

# Challenge: Create a  BankAccount Class
# Requirements:
# The class should have attributes:
# owner(string)
# balance(starts at 0 by default)
# Add methods:
# deposit(amount) - increase balance by amount
# withdraw(amount) - decrease balance if enough funds, otherwise show 'Insufficient Funds'
# display_balance() - show owner's name and current balance
# class BankAccount:
#     def __init__(self, owner:str, balance,):
#         self.owner = owner
#         self.balance = balance
    
#     def deposit(self, amount):
#             self.balance = self.balance + amount
#             return self.balance
    
#     def withdraw(self, amount):
#         if amount > self.balance:
#             message = f'Hello, you have insufficient funds to withdraw {amount}'
#         else:
#             self.balance = self.balance - amount
#             message = f'{amount} has been withdrawn. Your balance is {self.balance}'
#         return message
    
#     def display_balance(self):
#         print(f'Hello{self.owner}! Your current balance is {self.balance}')

# my_account = BankAccount('John', 0)
# print(my_account.deposit(20000))
# print(my_account.withdraw(10000))

# class Person:
#     def __init__(self, name, age:str, gender):
#         self.name = name
#         self.age = age
#         self.gender = gender
#     def display_details(self):
#         return f'My name is {self.name}, and I am {self.age} years old and I am a {self.gender}'

# class Student(Person):
#     def __init__(self, name, age:str, gender, grade, form, adm):
#         super().__init__(name, age, gender)
#         self.grade = grade
#         self.form = form
#         self.adm = adm
#     def display_details(self):
#         return f'My name is {self.name}, and I am {self.age} years old and I am student admission number {self.adm}, form {self.form} and I got grade {self.grade}'

# person1 = Person('Francisca', 21, 'Female')
# student1 = Student('Nick', 20, 'Male', 'A', 4, 'tech2025')

# print(person1.display_details())
# print(student1.display_details())

# Create a class Employee with attributes:
# Name
# salary 
# department
# Add a method display_info() that returns the employee's details.
# Create a class Manager that inherits from Employee and has additional attributes:
# Team_size
# Level
# Override display_info() to include the manager's team size and level in the output

# class Employee:
#     def __init__(self, name, salary,department):
#         self.name = name
#         self.salary = salary
#         self.department = department
#     def display_details(self):
#         return f'My name is {self.name}, my salary is {self.salary} and am in {self.department}'

# class Manager(Employee):
#     def __init__(self, name, salary, department, team_size, level):
#         super().__init__(name, salary, department)
#         self.team_size = team_size
#         self.level = level
#     def display_details(self):
#         return f'My name is {self.name}, my salary is {self.salary} and am in {self.department} and we are {self.team_size} as a company in {self.level}'


# Employee1 = Employee('Fran', 100000, 'HQ')
# Manager1 = Manager('John', 250000, 'HQ', 30, 'Upper Management')
# print(Employee1.display_details())
# print(Manager1.display_details())

# Create 3 classes
# 1. Bank Account (Parent Class)
#         Attributes
#         Account number
#         Balance
# Methods:
#     deposit(money) - adds money
#     withdraw (amount) - subtracts money if possible
#     get_balance() - returns balance

# 2. SavingsAccount(inherits BankAccount)
#     Extra Attribute: Interest Rate
#     Method: add_interest() - increase balance by balance x interest_rate

# 3. BusinessAccount (inherits BankAccount)
#     ExtraAttribute: loan_limit
#     Method: take_loan(amount) - increase balance if amount <= loan_limit

# Create an object of each type (Saving Account, Business Account)
# Perform deposits, withdrawals and special operations (add_interest, take_loan)
# Print balances after each step

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance
    
    def deposit(self, amount):
        self.balance = self.balance + amount
        return f'Hello! Deposit for {amount} in {self.account_number} is {self.balance}'
    
    def withdraw(self, amount):
        if amount >= self.balance:
            message = f'Hello! You have insufficient funds, balance for {self.account_number} is {self.balance}'
        else:
            self.balance = self.balance - amount
            message = f'{amount} has been withdrawn. New balance is {self.balance}'
        return message
    
    def display_details(self):
        return f'Hello! Your balance for {self.account_number} is {self.balance}'
    
class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance = 0, interest_rate = 0.00):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance = self.balance + interest
        return f'Hello! Interest {interest} added.You balance for {self .account_number} is {self.balance}'

class BusinessAccount(BankAccount):
    def __init__(self, account_number, balance = 0, loan_limit = 0):
        super().__init__(account_number, balance)
        self.loan_limit = loan_limit
    
    def take_loan(self, amount):
        if amount <= self.loan_limit:
            self.balance = self.balance + amount
            message = 'confirmed, you have received {amount} loan. Your new balance is {self.balance}'
        else:
            message = f'Loan of {amount} request failed. The amount is greater than the limit {self.loan_limit} loan limit'
            return message

my_account1 = BankAccount(12345678, 300000)    
print(my_account1.deposit(300000))
print(my_account1.withdraw(30000))
print(my_account1.display_details())
savings_account1 = SavingsAccount(12345679, 3290000, 5)
print(savings_account1)

savings = SavingsAccount('SAV501', 0)
print(savings.get_balance())

# Create a class called Payroll whose major task is to calculate an individual’s Net Salary by 
# getting the inputs basic salary and benefits. 
# Create 5 different class methods which will calculate the payee, nhif_deductions, nhdf_deductions, 
# nssf_deductions, gross_salary and net_salary. 

class Payroll:
    def __init__(self, basic_salary,benefits):
        self.basic_salary = basic_salary
        self.benefits = benefits
        
    def calc_gross(self):
        gross_salary = self.basic_salary + self.benefits
        return gross_salary
    
    def calc_nhdf(self, rate = 0.015):
        nhdf = self.calc_gross()*rate
        return nhdf
    # calculate nhif
    def nhif_deductions(self):
        gross_salary = self.calc_gross()
        if gross_salary >= 100000:
            return 1700
        elif gross_salary >= 90000 and gross_salary <= 99999:
            return 1600
        elif gross_salary >= 80000 and gross_salary <= 89000:
            return 1500
        elif gross_salary >= 70000 and gross_salary <= 79000:
            return 1400
        elif gross_salary >= 60000 and gross_salary <= 69000:
            return 1300
        elif gross_salary >= 50000 and gross_salary <= 59000:
            return 1200
        elif gross_salary >= 45000 and gross_salary <= 49000:
            return 1100
        elif gross_salary >= 40000 and gross_salary <= 44999:
            return 1000
        elif gross_salary >= 35000 and gross_salary <= 39000:
            return 950
        elif gross_salary >= 30000 and gross_salary <= 34999:
            return 900
        elif gross_salary >= 25000 and gross_salary <= 29999:
            return 850
        elif gross_salary >= 20000 and gross_salary <= 24999:
            return 750
        elif gross_salary >= 15000 and gross_salary <= 19999:
            return 600
        elif gross_salary >= 12000 and gross_salary <= 14999:
            return 500
        elif gross_salary >= 8000 and gross_salary <= 11999:
            return 400
        elif gross_salary >= 6000 and gross_salary >= 7999:
            return 300
        else:
            return 150
        
    def nssf_deductions(self):
        gross_salary = self.calc_gross
        if gross_salary < 8000:
            return 480
        elif salary >= 72000:
            salary = 72000
        return 0.06 * salary
    



basic = float(input('enter your basic salary: '))
benefits = float(input('Enter your benfits:')) 
user1 = Payroll(basic, benefits)
print(user1.calc_gross())