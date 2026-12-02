import json
 
def generate_profile():
    print("=== User Profile Generator ===")
 
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone Number: ")
    city = input("Enter City: ")
    skills = input("Enter Skills (comma-separated): ").split(",")
 
    profile = {
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Email": email,
        "Phone": phone,
        "City": city,
        "Skills": [skill.strip() for skill in skills]
    }
 
    file_name = f"{name.replace(' ', '_')}_profile.json"
 
    with open(file_name, "w") as file:
        json.dump(profile, file, indent=4)
 
    print("\nProfile Generated Successfully!")
    print(f"Saved as: {file_name}")
 
    print("\n----- User Profile -----")
    for key, value in profile.items():
        print(f"{key}: {value}")
 
generate_profile()
