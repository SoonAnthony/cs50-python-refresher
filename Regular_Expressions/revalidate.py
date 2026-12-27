import re
email = input("Enter your email:").strip()
if re.search(".+@.+", email):
    print("Valid email")
else:
    print("Invalid email")