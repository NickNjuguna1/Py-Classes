#Clean up the following variable to give the clean version in lower case. Using inbuilt methods in the str class
name = " JOHn ." # ". #“ to “john”
name = name.replace('', '')
print(name)
name = name.lower()
print(name)
name = name.replace('.', '')
print(name)
name = name.strip()
print(name)
#Slice the below string to get you the resulting sentence:
#sentence_one = “The Dog Breed is German Shepherd” only display “Breed is German”
sentence_one = 'The Dog Breed is German Shepherd'
sentence_one = sentence_one.find('Breed is German')
print(sentence_one)
sentence_one = 'The Dog Breed is German Shepherd'
sentence_one = sentence_one.find('n')
print(sentence_one)
sentence_one = 'The Dog Breed is German Shepherd'
sentence_one = sentence_one[8:23]
print(sentence_one)
#sentence_two = “Defeats for the Clinton forces, this was her moment of triumph” only display “Clinton forces”
sentence_two = 'Defeats for the Clinton forces, this was her moment of triumph'
sentence_two = sentence_two.find('C')
print(sentence_two)
sentence_two = 'Defeats for the Clinton forces, this was her moment of triumph'
sentence_two = sentence_two.find('s',16)
print(sentence_two)
sentence_two = 'Defeats for the Clinton forces, this was her moment of triumph'
print(sentence_two[16:30])
#Split the below sentence using a semicolon i.e ; And display length of the result.
#“The lazy dog; ran so fast; it hit the wall.”
sentence = 'The lazy dog ; ran so fast ; it hit the wall'
print(sentence.split(';'))
#first_name=" Joh.n" last_name=" Do,e" Clean up and display Full name i.e John Doe
first_name = " Joh.n "
print(first_name.replace('.', ''))
print(first_name.strip().replace('.', ''))
second_name = " Do,e"
print(second_name.strip().replace(',', ''))
full_name = first_name.strip().replace('.', '') + (' ') + (second_name.strip().replace(',', ''))
print(full_name)
# Having the string r = '["E","W","C"]' #Manipulate it to display EWC
r = '["E","W","C"]'
r = r.replace(',', '')
print(r)
r = r.replace("",'')
print(r)
r = r.replace('[', '')
print(r)
r = r.replace(']', '')
print(r)
r = r.replace(" ", '')
print(r)