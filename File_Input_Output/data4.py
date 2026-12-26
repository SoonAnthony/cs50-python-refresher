import csv
name = input("Enter your name:")
party = input("Enter your party:")
with open("data4.csv", "a", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([name, party])