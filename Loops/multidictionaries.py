students = [
    {"name":"Hermione", "house":"Gryffindor", "patronus":"Otter"},
    {"name":"Harry", "house":"Gryffindor", "patronus":"Stag"},
    {"name":"Ron", "house":"Gryffindor", "patronus":"Jack Russell Terrier"},
    {"name":"Draco", "house":"Slytherin", "patronus":None}
]
# students has a list of dictionnaries
# you know a dictionary because of curly braces at the beginning and at the end
# so this dictionary has 3 words 'name', 'house' and 'patronus'

for student in students:
    print(student) # to see what is the list

for student in students:
    print(student["name"])  # to see the name of each student
print("To see the name, house and patronus of each student:")
for student in students:
    print(student["name"], student["house"], student["patronus"], sep=" ,")