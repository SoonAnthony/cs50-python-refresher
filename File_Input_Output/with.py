name = input("Whats your name?")

with open("name.txt", "a", encoding="utf-8") as file:
    file.write(f"{name}\n")
    