
'''
name = input("What's your name?    ").strip()
if "," in name:
    last, first = name.split(", ")
    name = f"{first} {last}"
print(f"{name}")
'''

import re
name = input("What's your name?")
#if matches := re.search(r"^(.+), *(.+)$", name): - Allows you to do it in one line.
matches = re.search(r"^(.+), *(.+)$", name)
if matches:
    name = matches.group(2) + " " + matches.group(1)
#    last, first = matches.groups()
#    name = f"{first} {last}"
    #last = matches.group(1)
    #first = matches.group(2)
    #name = f"{first} {last}"
print(f"Hello, {name}")