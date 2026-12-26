import csv
name = input("Enter your name:")
party = input("Enter your party:")
with open("data4.csv", "a", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "party"])
    writer.writerow({"name": name, "party": party})