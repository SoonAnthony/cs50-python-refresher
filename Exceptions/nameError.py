#NameError happens when Python hits a name it can't find in any accessible scope.
try:
    x = int(input("Enter a number:"))
    # The input is not being copied to x because the ValueError is raised before the assignment can happen.
    #Therefore, variable x is not defined when the print statement is executed.
except ValueError:
    print(f'The value is not a valid number. Please enter a valid integer.')

print(f"You entered:{x}") 
