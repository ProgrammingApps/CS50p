import re
"""
Begins with #
Composed of 6 Characters
0-9, A-F
"""
def main():
    code = input("Hexidecimal colour code: ").strip().upper()
    pattern = r"^#[A-F0-9]{6}$"
    match = re.search(pattern, code)

    if match:
        print(f"Valid. Match with {match.group()}")
    else:
        print("Invalid.")



main()