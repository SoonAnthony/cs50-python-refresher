email = input("What's your email?")
username, domain =email.split("@")
if username and domain:
    print("Valid email")
else:
    print("Invalid email")