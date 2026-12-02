#Here we use try and except keyword to catch value error and other types of errors except SyntaxError
try:
    x = int(input("Enter a number:"))
    print(f"You entered:{x}")
except ValueError:
    print(f'The value is not a valid number. Please enter a valid integer.')

