with open("data.csv", encoding="utf-8") as file:
    for line in file:
        row = line.strip().split(",")
        print(f"{row[0]} was born in {row[1]} and is of gender {row[2]}")