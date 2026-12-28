import re
email = input("Enter your email:").strip()
if re.search(r"^[^@]+@[^@]+\.edu$", email):
    print("Email is valid")
else:
    print("Invalid Email")