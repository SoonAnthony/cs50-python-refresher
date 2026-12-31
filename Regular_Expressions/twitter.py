import re
url = input("URL:").strip()
username = re.sub(r"https://x.com/", "", url)
print(f"Your username is: {username}")