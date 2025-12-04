from sys import argv

fruit = [
    {'kind': 'Apples',  'count': 12, 'rating': 'AAA'},
    {'kind': 'Oranges', 'count': 1,  'rating': 'B'},
    {'kind': 'Pears',   'count': 2,  'rating': 'A'},
    {'kind': 'Grapes',  'count': 14, 'rating': 'UR'}
];

cars = [
    {'type': 'Cadillac', 'color': 'Black',
     'size': 'Big', 'miles': 34500},
    {'type': 'Corvette', 'color': 'Red',
     'size': 'Little', 'miles': 1000000},
    {'type': 'Ford', 'color': 'Blue',
     'size': 'Medium', 'miles': 1234},
    {'type': 'BMW', 'color': 'White',
     'size': 'Baby', 'miles': 7890}
];

languages = [
    {'name': 'Python', 'speed': 'Slow',
     'opinion': ['Terrible', 'Mush']},
    {'name': 'JavaScript', 'speed': 'Moderate',
     'opinion': ['Alright', 'Bizarre']},
    {'name': 'Perl6', 'speed': 'Moderate',
     'opinion': ['Fun', 'Weird']},
    {'name': 'C', 'speed': 'Fast',
     'opinion': ['Annoying', 'Dangerous']},
    {'name': 'Forth', 'speed': 'Fast',
     'opinion': ['Fun', 'Difficult']},
];

print(str(fruit[0]['count']))
print(str(fruit[0]['rating']))
print(str(fruit[2]['count']))
print(str(fruit[1]['kind']))
print(str(fruit[3]['kind']))
print(str(fruit[3]['count']))
print(str(fruit[0]['kind']))
print('\n')
print(str(cars[0]['size']))
print(str(cars[1]['color']))
print(str(cars[2]['miles']))
print(str(cars[3]['color']))
print(str(cars[3]['miles']))
print(str(cars[0]['color']))
print(str(cars[0]['miles']))
print(str(cars[2]['color']))
print('\n')
#Slow
print(str(languages[0]['speed']))
#Alright
print(str(languages[1]['opinion'][0]))
#Dangerous
print(str(languages[3]['opinion'][1]))
#Fast
print(str(languages[3]['speed']))
#Difficult
print(str(languages[4]['opinion'][1]))
#Fun
print(str(languages[4]['opinion'][0]))
#Annoying
print(str(languages[3]['opinion'][0]))
#Weird
print(str(languages[2]['opinion'][1]))
#Moderate
print(str(languages[2]['speed']))