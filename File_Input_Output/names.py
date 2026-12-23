names = []

for _ in range(3):
    name = input("What is your name?")
    names.append(name)

for i in sorted(names):
    print(i)