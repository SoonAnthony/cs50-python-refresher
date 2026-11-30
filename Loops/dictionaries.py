students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin"
}

print(students["Draco"])

print("lets use for loop here")
for student in students:
    print(student)

print("To combine both Key and value in for loop we:")
for student in students:
    print(student, students[student])
print("To separate key and value with comma we:")
for student in students:
    print(student, students[student], sep=", ")