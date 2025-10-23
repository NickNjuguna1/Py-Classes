# my_tuple = (100,200,300,400)
# print(type(my_tuple))

my_tuple = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
# Display Friday
# Display Tuesday to Friday
# Change Sunday to Sun
# Display the Tuple
print(my_tuple[4])
print(my_tuple[1:5])
my_tuple = list(my_tuple)
my_tuple[6] = 'Sun'
my_tuple = tuple(my_tuple)
print(my_tuple)