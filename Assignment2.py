'''
Name: Swaraj Sahay Verma
Enrollment NO.: 0157AL231210
Batch: 5
Batch Timing: 10:30am to 12:10pm

Assignment 2: Student Registration System

'''

users ={
    "swaraj": {"password": "swaraj123",
               "age": "20",
               "name": "Swaraj Sahay Verma",
               "contact": "9876543210",
               "whatsapp": "9876543210",
               "email": "abc@gmail.com",
               "course": "B.Tech",
               "branch": "AIML",
               "section": "C",
               "college": "LNCT",
               "city": "Bhopal",
               }
    ,
        "raj": {"password": "raj",
                "age": "21",
                "name": "Raj Kumar",
                "contact": "1234567890",
                "whatsapp": "1234567890",
                "email": "xyz@gmail.com",
                "course": "B.Tech",
                "branch": "CSE",
                "section": "B",
                "college": "LNCT&S",
                "city": "Bhopal",
             }
        
}

logged = False
current_user = None


def register():
    global users, logged, current_user
    print("\n--- Registration ---")
    username = input("Enter username: ")

    if username in users:
        print("Already registered, please login.")
        return

    password = input("Enter password: ")
    age = input("Enter age: ")
    name = input("Enter full name: ")
    contact = input("Enter contact number: ")
    whatsapp = input("Enter whatsapp number: ")
    email = input("Enter email : ")
    course = input("Enter course: ")
    branch = input("Enter branch: ")
    section = input("Enter section: ")
    college = input("Enter college name: ")
    city = input("Enter city : ")
    

    users[username] = {
        "password": password,
        "age": age,
        "name": name,
        "contact": contact,
        "whatsapp": whatsapp,
        "email": email,
        "course": course,
        "branch": branch,
        "section": section,
        "college": college,
        "city": city  
    }

    logged = True
    current_user = username
    print("Successfully registered and logged in!")
    show_profile()


def login():
    global users, logged, current_user
    print("\n--- Login ---")
    username = input("Enter username: ")

    if username not in users:
        print("Not registered. Please register first.")
        return

    password = input("Enter password: ")

    if users[username]["password"] == password:
        logged = True
        current_user = username
        print("Login successful!")
        show_profile()
    else:
        print("Wrong password.")


def show_profile():
    global logged, current_user, users
    print("\n--- Show Profile ---")
    if logged and current_user:
        profile = users[current_user]
        print(f"Username: {current_user}")
        print(f"Password: {profile['password']}")
        print(f"Age: {profile.get('age')}")
        print(f"Full Name: {profile.get('name')}")
        print(f"Contact No.: {profile['contact']}")
        print(f"Whatsapp No.: {profile.get('whatsapp')}")
        print(f"Email: {profile.get('email')}")
        print(f"Course: {profile['course']}")
        print(f"Branch: {profile['branch']}")
        print(f"Section: {profile['section']}")        
        print(f"College: {profile.get('college')}")
        print(f"City: {profile.get('city')}")
    else:
        print("Please login first.")


def update_profile():
    global logged, current_user, users
    print("\n--- Update Profile ---")
    if not logged or not current_user:
        print("Please login first.")
        return

    choice = input("""Choose an option:
    1 - Edit username
    2 - Edit password
    3 - Edit age
    4 - Edit name
    5 - Edit contact number
    6 - Edit whatsapp number
    7 - Edit email
    8 - Edit course
    9 - Edit branch
    10 - Edit section
    11 - Edit college
    12 - Edit city
    Enter choice: """)

    profile = users[current_user]

    if choice == "1":
        new_username = input("Enter new username: ")
        if new_username in users:
            print("Username already taken.")
        else:
            users[new_username] = users.pop(current_user)
            current_user = new_username
            print("Username updated successfully!")

    elif choice == "2":
        new_password = input("Enter new password: ")
        profile["password"] = new_password
        print("Password updated successfully!")
        
    elif choice == "3":
        new_age = input("Enter new age: ")
        profile["age"] = new_age
        print("Age updated successfully!")
        
    elif choice == "4":
        new_name = input("Enter new full name: ")
        profile["name"] = new_name
        print("Full name updated successfully!")

    elif choice == "5":
        new_contact = input("Enter new contact number: ")
        profile["contact"] = new_contact
        print("Contact number updated successfully!")
        
    elif choice == "6":
        new_whatsapp = input("Enter new whatsapp number: ")
        profile["whatsapp"] = new_whatsapp
        print("Whatsapp number updated successfully!")
        
    elif choice == "7":
        new_email = input("Enter new email: ")
        profile["email"] = new_email
        print("Email updated successfully!")
        
    elif choice == "8":
        new_course = input("Enter new course: ")
        profile["course"] = new_course
        print("Course updated successfully!")

    elif choice == "9":
        new_branch = input("Enter new branch: ")
        profile["branch"] = new_branch
        print("Branch updated successfully!")

    elif choice == "10":
        new_section = input("Enter new section: ")
        profile["section"] = new_section
        print("Section updated successfully!")
         
    elif choice == "11":
        new_college = input("Enter new college name: ")
        profile["college"] = new_college
        print("College updated successfully!")
           
    elif choice == "12":
        new_city = input("Enter new city: ")
        profile["city"] = new_city
        print("City updated successfully!")
         
    else:
        print("Invalid option.")


def logout():
    global logged, current_user
    if logged:
        print(f"Bye {current_user}, you are logged out.")
        logged = False
        current_user = None
    else:
        print("No user is currently logged in.")


def terminate():
    print("Exiting the program. Goodbye!")
    exit()


def main():
    while True:
        print("\n=== Welcome to the Site ===")
        response = input("""Choose an option:
    1 - Register
    2 - Login
    3 - Show Profile
    4 - Update Profile
    5 - Logout
    6 - Exit
    Select option (1/2/3/4/5/6): """)

        if response == "1":
            register()
        elif response == "2":
            login()
        elif response == "3":
            show_profile()
        elif response == "4":
            update_profile()
        elif response == "5":
            logout()
        elif response == "6":
            exit()  
        
        else:
            print("Invalid choice, please try again.")

main()

