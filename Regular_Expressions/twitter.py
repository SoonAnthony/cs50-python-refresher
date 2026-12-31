import re
url = input("Enter a URL:").strip()
username = re.sub(r"^(https?://)?(www\.)?x\.com/","", url)
print(f"Username:{username}")