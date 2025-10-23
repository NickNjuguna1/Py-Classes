# successful = True
# for number in range(3):
#         print('Retry')
#         if successful:
#               print('Successful')
#               break
# else:
#        print('Attempted 3 times and failed')

# count = 0
# for number in range(1, 10):
#        if number % 2 == 0:
#              count += 1
#              print(number)
# print(f'We have {count} even numbers')

# fruits = ['apple', 'banana', 'mango', 'tomato', 'orange']
# for i in fruits:
#       print(i)

# # create a list of numbers between 10 and 50
# numbers = list(range(10,50))
# for num in numbers:
#        print(num)

# # create a list of numbers between 10 and 150, iterate and display even numbers
# numbers = list(range(10,150))
# for i in numbers:
#        if i % 2 == 0:
#              print(i)

# # Store even numbers in a list and print
# numbers = list(range(1, 150))
# even_numbers = []
# for i in numbers:
#     if i % 2 == 0:
#           even_numbers.append(i)
# print(even_numbers)

# # Store numbers divisible by 5 in a list between 1 and 500
# number = list(range(1, 500))
# divisible = []
# for i in number:
#       if i % 5 == 0:
#             divisible.append(i)
# print(divisible)

# PAGE 62
# Write a program that displays a numbers 1 to 50 inside a list.
numb = [list(range(1, 50))]
for i in numb:
      print(i)

# From 1 above display the ones divisible by 7 or 5 inside a list.
numb = list(range(1,50))
divisible = []
for i in numb:
      if i % 5 == 0 or i % 7 == 0:
            divisible.append(i)
print(divisible)

# Find sum and average of values in the range between 10 to 40.
num = list(range(10,40))
total_sum = sum(num)
average = total_sum / len(num)
print(num)
print(total_sum)
print(average)

# Put in a list the first 10 odd numbers between 10 to 50.
numb = list(range(10,50,))
odd_numbers = []
for i in numb:
      if i % 2 != 0:
            odd_numbers.append(i)   
      if len(odd_numbers) == 10:
            break
print(odd_numbers) # print(odd_numbers[0:11]) - indexing already used on line 72

# write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
# list = [1,2,3,4,5,6,7,8,9,10]
# number = input('Enter number: ')
# for i in list:
#        if number == input * i:
#               print(number)
       
# # Write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
num1 = list(range(1,50))
even_numbers = []
count = 0
for i in num1:
       if i % 2 == 0:
              count += 1
              even_numbers.append(i)
print('We have',count,'even numbers')

# ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ] # Display the total quantity of the 3 above.
ls1 = [("Jay", '20'), ("Mo", '30'), ("Mya", '32')] # number 10
total = 0
for i in ls1:
       total = total + str(i[1])
print(total)