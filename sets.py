# my_set = {10,20,30,40,50,30,20}
# print(my_set)
# my_set.add(100)
# print(my_set)
days = {"monday","tuesday","wednesday","thursday","friday","saturday","sunday","sunday","sunday","sunday"}
print(days)
# Remove friday and sunday from the set using methods.
# Add them back to the set
days.discard('friday')
days.discard('sunday')
print(days)
days.add('friday')
days.add('sunday')
print(days)