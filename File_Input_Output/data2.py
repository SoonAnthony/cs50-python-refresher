import csv
with open("data2.csv", encoding="utf-8") as file:
    reader = csv.reader(file, skipinitialspace=True)
    for row in reader:
        print(f"{row[0]} was born in {row[1]} and is of gender {row[2]}")
        