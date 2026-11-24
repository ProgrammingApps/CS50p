"""
email = input("What's your email?").strip()

username, domain = email.split("@")

if username and domain.endswith(".com"):
    print("Valid")
else:
    print("Invalid")
"""

"""
import re

email = input("What's your email?").strip()
if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.com$", email):
    print("valid")
else:
    print("invalid")

"""

import re

email = input("What's your email?").strip()
if re.search(r"^\w+@\w+(\.com|\.co\.uk)$", email, re.IGNORECASE):
    print("valid")
else:
    print("invalid")