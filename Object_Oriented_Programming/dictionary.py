def main():
    student = get_student()
    print(f"{student["name"]} lives in {student["house"]} and is a senior Software Engineer!")

def get_student():
    name = input("Enter your name:").strip()
    house = input("Enter your house:").strip()
    return {
        "name": name,
        "house": house,
    }

if __name__ == "__main__":
    main()