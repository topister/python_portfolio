def text_processor():
    full_name = input("Enter your full name: ").strip()

    if not full_name:
        print("Please enter a valid name.")
        return

    print(f"Full Name in uppercase: {full_name.upper()}")
    print(f"Full Name in lowercase: {full_name.lower()}")
    print(f"Full Name in title case: {full_name.title()}")
    print(f"Full Name length: {len(full_name)}")
    print(f"Full Name split: {full_name.split()}")

text_processor()