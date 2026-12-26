import csv
with open("data3.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file, skipinitialspace=True)
    for row in reader:
        print(f"{row['name']} was born in {row['date of birth']} and is of gender {row['gender']}")