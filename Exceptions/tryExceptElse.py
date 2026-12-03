# lets use else to try and fix the NameError

try:
    x = int(input("Enter a number:"))
except ValueError:
    print(f"The value is not a valid number. Please enter a valid integer.")
else:
    print(f'You entered: "{x}"')
     