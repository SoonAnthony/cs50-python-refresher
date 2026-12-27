email = input("What's your email?")
if "@" in email and "." in email:
    print("Valid email address.")
else:
    print("Invalid email address.")