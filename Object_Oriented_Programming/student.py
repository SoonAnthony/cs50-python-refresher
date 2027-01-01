def main():
    name, house = get_student()
    print(f"{name} lives in {house} and is ready to learn python!")
    #print(f"{name} from {house} is ready to learn python!")

def get_student():
    name = input("Enter your name:").strip()
    house = input("Enter your house:").strip()
    return name, house

if __name__ =="__main__":
    main()