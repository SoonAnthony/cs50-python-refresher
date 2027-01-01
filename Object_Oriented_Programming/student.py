def main():
    name = get_name()
    house = get_house()
    print(f"{name} from {house} is ready to learn python!")

def get_name():
    name = input("Enter your name:").strip()
    return name

def get_house():
    house = input("Enter your house:").strip()
    return house
if __name__ =="__main__":
    main()