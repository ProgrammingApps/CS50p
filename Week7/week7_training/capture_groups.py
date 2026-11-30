import re

locations = {"+44": "United Kingdom of Great Britain and Northern Ireland", "+1" : "United States of America", "+62": "Indonesia"}

def main():
    pattern = r"(?P<country_code>\+\d{1,3}) \d{3}-\d{3}-\d{4}"
    number = input("Number: ")

    match = re.search(pattern, number)
    if match:
        country_code = match.group("country_code") #can also use (1)
        print(f"Valid, phone number if from {locations[country_code]}")
    else:
        print("Invalid")

main()