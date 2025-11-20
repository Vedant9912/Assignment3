# Name: Vedant Wagadre
# Enrollment: 0103AL231225
# Batch: 5
# Batch Time: 10:30
import random , datetime
logged_user = ''
logged = False

# Admin credentials
admin_user = 'Vedant'
admin_pass = 'admin123'



dictfile={}
def register():
    global dictfile
    print("--- New User Registration ---")
    Userid = input("1. Enter the User ID (Username): ")
    
    if Userid in dictfile.keys():
        print(' User ID already taken. Please try again.')
        return

    #Password
    password = input("2. Create Password: ")

    details = {}
    details['Password'] = password
    details['Name'] = input("3. Enter Full Name: ")
    details['Email'] = input("4. Enter Email Address: ")
    details['Phone'] = input("5. Enter Phone Number: ")
    details['College_ID'] = input("6. Enter College ID/Roll No: ")
    details['Branch'] = input("7. Enter Branch: ")
    details['City'] = input("8. Enter City: ")
    details['Pincode'] = input("9. Enter Pincode: ")
    details['DOB'] = input("10. Enter Date of Birth (DD-MM-YYYY): ")
    dictfile[Userid] = details
    
    print(" Registration successful! Your data is:")
    print(f"User ID: {Userid}, Name: {details['Name']}, Email: {details['Email']}")

def login():
    global logged_user
    global logged
    global dictfile
    if logged:
        print(f" You are already logged in as **{logged_user}**.")
        return
    
    
    
    Userid = input("Enter your user ID: ")
    password = input("Enter your password: ")




    # Check if admin
    if Userid == admin_user and password == admin_pass:
        logged_user = admin_user
        logged = True
        print(" Admin login successful!")
        return

    # Normal user login
    if Userid in dictfile:
        if dictfile[Userid]["Password"] == password:
            logged_user = Userid
            logged = True
            print(f" Login successful! Welcome back, **{logged_user}**!")
        else:
            print(" Login failed: Incorrect password.")
    else:
        print(" Login failed: User ID not found. Please register first.")
        pass

def show_profile():
    global logged_user
    global logged
    if logged:
        user_data = dictfile[logged_user]
        print("👤 User Profile")
        print(f"Logged in User ID: **{logged_user}**")
        print(f"Name: {user_data['Name']}")
        print(f"Email: {user_data['Email']}")
        print(f"Phone: {user_data['Phone']}")
        print(f"College ID: {user_data['College_ID']}")
        print(f"Branch: {user_data['Branch']}")
        print(f"City: {user_data['City']}")
        print(f"Pincode: {user_data['Pincode']}")
        print(f"DOB: {user_data['DOB']}")
        print("Status: Logged In ")
    else:
        print(" You need to **log in** first to view your profile.")

def update_profile():
    global logged_user
    global logged
    global dictfile
    if not logged:
        print(" You need to **log in** first to update your profile.")
        return
    profile=dictfile[logged_user]
    while True:
        print("Update options:")
        print("1 - Update fields (Name, Email, Phone, Branch, etc.)")
        print("2 - Change password")
        print("3 - Back to main menu")
        choice = input("Choose 1/2/3: ").strip()

        if choice == "1":
            print(" Update Fields (Leave blank to keep current value)")
            
            # Name
            new_name = input(f"Full Name (Current: {profile['Name']}): ").strip()
            if new_name != "":
                profile['Name'] = new_name
            
            # Email
            new_email = input(f"Email (Current: {profile['Email']}): ").strip()
            if new_email != "":
                profile['Email'] = new_email

            # Phone
            new_phone = input(f"Phone (Current: {profile['Phone']}): ").strip()
            if new_phone != "":
                profile['Phone'] = new_phone

            # College_ID
            new_id = input(f"College ID/Roll No (Current: {profile['College_ID']}): ").strip()
            if new_id != "":
                profile['College_ID'] = new_id

            # Branch
            new_branch = input(f"Branch (Current: {profile['Branch']}): ").strip()
            if new_branch != "":
                profile['Branch'] = new_branch
            
            # City
            new_city = input(f"City (Current: {profile['City']}): ").strip()
            if new_city != "":
                profile['City'] = new_city
            # Pincode
            new_pincode = input(f"Pincode (Current: {profile['Pincode']}): ").strip()
            if new_pincode != "":
                profile['Pincode'] = new_pincode
            
            # DOB
            new_dob = input(f"DOB (DD-MM-YYYY) (Current: {profile['DOB']}): ").strip()
            if new_dob != "":
                profile['DOB'] = new_dob
            
            print(" Profile fields updated successfully!")
        elif choice == "2":
            print("--- Change Password ---")
            old_password = input("Enter your current password for verification: ").strip()
            if profile["Password"] == old_password:
                new_password = input("Enter the new password: ").strip()
                confirm_password = input("Confirm the new password: ").strip()
                if not new_password:
                    print(" New password cannot be empty.")
                elif new_password != confirm_password:
                    print(" Confirmation password is not matching.")
                else:
                    profile["Password"] = new_password
                    print(" Password updated successfully!")
            else:
                print(" Verification failed: Incorrect current password.")
        elif choice == "3":
            print(" Going back to main menu...")
            break 
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

def logout():
    global logged
    global logged_user
    logged=False
    logged_user=None
    print("Logout Successfully")

def terminate():
    print("Thank you for using LNCT system. Exiting...")
    exit()



def admin_menu():
    global dictfile
    while True:
        print("--- Admin Menu ---")
        print("1. View all users")
        print("2. View all scores")
        print("3. Back to Main Menu")
        choice = input("Choose 1/2/3: ").strip()
        if choice == '1':
            if dictfile:
                for uid, data in dictfile.items():
                    print(f"UserID: {uid}, Name: {data['Name']}, Email: {data['Email']}")
            else:
                print("No users registered yet.")
        elif choice == '2':
            try:
                with open("SCORES.txt", "r") as f:
                    lines = f.readlines()
                if not lines:
                    print("No scores available.")
                for line in lines:
                    print(line.strip())
            except FileNotFoundError:
                print("No scores file found.")
        elif choice == '3':
            break
        else:
            print("Invalid choice")







def load_questions(filename):
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
        questions = []
        for line in lines:
            parts = line.strip().split('|')
            if len(parts) == 6:
                q, o1, o2, o3, o4, correct = parts
                questions.append({
                    'q': q,
                    'options': [o1, o2, o3, o4],
                    'correct': int(correct)
                })
        random.shuffle(questions)
        return questions
    except FileNotFoundError:
        print(f" Error: File {filename} not found!")
        return []


def attempt_quiz():
    global logged_user, dictfile
    print("Select Category")
    print("1. DSA")
    print("2. DBMS")
    print("3. PYTHON")
    choice = input("Choose 1/2/3: ").strip()

    if choice == '1':
        filename = 'DSA.txt'
        category = 'DSA'
    elif choice == '2':
        filename = 'DBMS.txt'
        category = 'DBMS'
    elif choice == '3':
        filename = 'PYTHON.txt'
        category = 'PYTHON'
    else:
        print("Invalid category.")
        return
    questions = load_questions(filename)
    if not questions:
        print("No questions available.")
        return
    

    score = 0
    total = min(5, len(questions))  # Ask 5 random questions
    for i in range(total):
        q = questions[i]
        print(f"Q{i+1}: {q['q']}")
        for j, opt in enumerate(q['options'], 1):
            print(f"{j}. {opt}")
        ans = input("Enter your choice (1-4): ").strip()
        if ans == str(q['correct']):
            score += 1

    print(f" You scored {score}/{total}")
    
    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    with open("SCORES.txt", "a") as f:
        f.write(f"{logged_user},{category},{score}/{total},{now}\n")

def view_scores():
    global logged_user
    print("--- Your Quiz Scores ---")
    try:
        with open("SCORES.txt", "r") as f:
            lines = f.readlines()
        found = False
        for line in lines:
            uid, category, marks, dt = line.strip().split(',')
            if uid == logged_user:
                print(f"Category: {category} | Score: {marks} | Date: {dt}")
                found = True
        if not found:
            print("No quiz attempts found for your account.")
    except FileNotFoundError:
        print("No scores available yet.")








def quiz_submenu():
    while True:
        print("--- Quiz Menu ---")
        print("1. Attempt Quiz")
        print("2. View My Scores")
        print("3. Back to Main Menu")
        ch = input("Choose 1/2/3: ").strip()
        if ch == '1':
            attempt_quiz()
        elif ch == '2':
            view_scores()
        elif ch == '3':
            break
        else:
            print("Invalid option.")

def main():
    while True:
        print("Welcome in LNCT")
        response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Quiz Menu
        7. Main Menu
        8. Exit.

            select option 1/2/3/4/5/6/7: ''')
        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == "6":
            if logged:
                if logged_user == admin_user:
                    admin_menu()
                else:
                    quiz_submenu()
            else:
                print("Please login first.")

        elif response == '7':
            main()
        elif response == '8':
            terminate()
        else:
            print("Invalid Choice, Please select correct option")
            continue
main()