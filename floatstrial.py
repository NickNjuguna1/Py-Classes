# Convert a float to an integer with an inbuilt function in Python
temp = 56.8926 # to 57
temp = round(temp)
print(temp)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.89
temp = round(temp,2)
print(temp)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.893
temp = round(temp,3)
print(temp)
# Convert the float below to give the results as follows
temp = 56.8926 # to 8.926
# NB: Use string slice & concatenation, but have result as float
temp = str(temp)
temp = temp[3:7]
temp = temp[0] + '.' + temp[1:4]
print(temp)
temp = float(temp)
print(temp)
print(type(temp))

# PAGE 34 TRIALS

Days_of_week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday' , 'Sunday']
print(Days_of_week[5])
print(len(Days_of_week))
if 'Chooseday' in Days_of_week:
    print('True')
else:
    print('False')

del Days_of_week[6]
print(Days_of_week)
Days_of_week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday' , 'Sunday']
Days_of_week[6] = 'Chooseday'
print(Days_of_week)
Days_of_week.append('My day off')
print(Days_of_week)