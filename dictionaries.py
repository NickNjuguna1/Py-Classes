my_dict = {
    'name' :'Francisca',
    'age' : 21,
    'home' : 'Ngong',
    'Country' : 'Mozambique',
}
print(my_dict['Country'])
print(my_dict.get('Country'))
my_dict['skills'] = ['HTML', 'CSS', 'JSS', 'Python']
print(my_dict['skills'][2])
print(my_dict.get('skills')[2])

mixed_data = {
    'name' : 'Alex',
    'age' : 35,
    'height' : 5.9,
    'is_employed' : True,
    'hobbies' : ['cycling', 'reading'],
    'spouse' : None,
    'address' : {
        'city' : 'San Francisco',
        'zip' : '94107',
        'coordinates' : (37.7749, -122.4194)
    },
    'skills' : {
        'programming' : ['Python', 'JavaScript'],
        'tools' : ['Git', 'Docker']

    } 
}
#display zip
print(mixed_data['address']['zip'])
#display docker
print(mixed_data['skills']['tools'][1])
#add country key to address
mixed_data['address']['Country'] = 'USA'
print(mixed_data)
# add -400.123 to coordinates
mixed_data['address']['coordinates'] = list (mixed_data['address']['coordinates'])
mixed_data['address']['coordinates'].append(-400.123)
mixed_data['address']['coordinates'] = tuple(mixed_data['address']['coordinates'])
print(mixed_data['address'])
# update spouse to Mary
mixed_data['spouse'] = 'Mary'
print(mixed_data)
# add a skill experience to skill as a list of values 'google, microsoft, Meta
mixed_data['skills']['Experience'] = ['Google', 'Microsoft', 'Meta']
print(mixed_data)