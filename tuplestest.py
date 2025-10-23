# numbers = (10, 20, 30, 40, 50) Add 60 to the end,Replace 30 with 35.
numbers = (10, 20, 30, 40, 50)
numbers = list(numbers)
numbers.append(60)
numbers = tuple(numbers)
print(numbers)

numbers = (15, 5, 30, 25, 10) # change 30 to 35, arrange the elements in ascending order.
numbers = list(numbers)
numbers[2] = 35
numbers = tuple(numbers)
print(numbers)
numbers = list(numbers)
numbers.sort()
numbers = tuple(numbers)
print(numbers)

fruits = ("apple", "banana", "cherry", "banana", "mango", "banana") 
# Count occurrences of "banana",Remove all occurrences of "banana".
print(fruits.count('banana'))
fruits = list(fruits)
fruits.remove('banana')
fruits = tuple(fruits)
print(fruits)

names = ("Alice", "Bob", "Charlie", "David") # Reverse the order of elements using sort method.
names = list(names)
names.sort(reverse = True)
names = tuple(names)
print(names)

# colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple", "orange"]
colors = ("red", "blue", "green") # add "yellow" at index 1, Extend with ["purple", "orange"]
colors = list(colors)
colors.insert(1,'yellow')
colors = tuple(colors)
print(colors)
colors = list(colors)
colors.extend(["purple", "orange"])
colors = tuple(colors)
print(colors)