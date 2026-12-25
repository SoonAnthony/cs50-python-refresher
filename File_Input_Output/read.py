with open("name.txt", "r", encoding="utf-8") as file:
    names = file.readlines()
    for name in names:
        print(name.strip())