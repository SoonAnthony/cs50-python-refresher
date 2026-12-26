names = []
with open("name.txt", encoding="utf-8") as file:
    people = file.readlines()
    for person in people:
        names.append(person.strip())
for name in sorted(names):
    print(f"Hello, {name}")