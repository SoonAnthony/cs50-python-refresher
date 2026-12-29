import re

email = input("Enter your email:").strip()
if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print("Valid Email")
else:
    print("Invalid Email")
