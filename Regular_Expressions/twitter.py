import re
url = input("Enter a URL:").strip()
username = re.search(r"^(?:https?://)?(?:www\.)?x\.com/(.+)", url, re.IGNORECASE)
if username:
    print("Username:", username.group(1))
else:
    print("Invalid URL")