def main():
    number = get_int()
    print(f"You entered: {number}")

def get_int():
    while True:
        try:
            x = int(input("Enter a number:"))
        except ValueError:
            print("Oops! That was not a valid number. Try again...")
        else:
            break
    return x

main()
