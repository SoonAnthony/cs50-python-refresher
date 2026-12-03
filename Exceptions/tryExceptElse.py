# lets use else to try and fix the NameError
while True:
    try:
        x = int(input("Enter a number:"))
    except ValueError:
        print(f"The value is not a valid number. Please enter a valid integer.")
    else:
        break
print(f"You entered:{x}")
