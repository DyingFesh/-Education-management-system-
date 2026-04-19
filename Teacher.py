#password scrambling for protection
def scramble_password(password):
    """this changes the vowels to respective numbers
    people who gain access to see the text file cant easily crack the password
    unless they know how it's done"""
    replacements = {'a': '1', 'e': '2', 'i': '3', 'o': '4', 'u': '5',
                 'A': '6', 'E': '7', 'I': '8', 'O': '9', 'U': '0'}

    #entered password is reversed
    reversed_password = password [::-1]

    #placeholder for assembling scrambled password according to the replacements
    scrambled_password = ""
    for char in reversed_password:
        if char in replacements:
            #replacing
            scrambled_password += replacements[char]
        else:
            scrambled_password += char
    return scrambled_password

#unscrambles scrambled password
def unscramble_password(password):
    replacements = {'a': '1', 'e': '2', 'i': '3', 'o': '4', 'u': '5',
                    'A': '6', 'E': '7', 'I': '8', 'O': '9', 'U': '0'}

    # Step 1: Replace characters
    scrambled = ''.join(replacements.get(char, char) for char in password)

    # Step 2: Reverse the scrambled result
    return scrambled[::-1]

def staff_login():
    max_attempts = 3
    attempts = 0
    print("Welcome to the Staff Portal!")
    while attempts < max_attempts:
        #input id and password
        staff_id = input("Please input your staff ID: ").strip().upper()
        staff_password = input("Please input your password: ").strip()

        found = False

        with open("staff_login.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) != 2:
                    continue  # Skip invalid lines

                s_id, s_password = data

                if staff_id == s_id:
                    found = True
                    if scramble_password(staff_password) == s_password:
                        print("Login successful")
                        staff_menu()
                    else:
                        print("Password does not match, please try again.")
                        break  # Exit loop to re-enter login details

        if not found:
            print("Staff ID not found, please try again.")
        # Increase attempt count
        attempts += 1
        remaining_attempts = max_attempts - attempts
        print(f"Login failed. Invalid username or password.")

        # Display remaining attempts
        if remaining_attempts > 0:
            print(f"You have {remaining_attempts} attempt(s) remaining.\n")
        else:
            print("Maximum login attempts reached. Access denied.\n")

    return False  # Return False if all attempts fail

def student_registration():
    student_name = input("Enter student name: ")
    student_age = input("Enter student age: ")
    student_gender = input("Enter student gender: ")
    student_dob = input("Enter student date of birth: ")
    student_contact = input("Enter student contact information: ")
    student_edu = input("Enter student education background (SPM/IGCSE/O-levels): ")
    student_doc = input("Documents submitted? (Submitted/ Not submitted): ")
    with open("enrollmentproposal.txt", 'a') as file:
        file.write(f"{student_name}|{student_age}|{student_gender}|{student_dob}|{student_contact}|{student_edu}|{student_doc}|Pending\n")
    print("Student information added.")
    staff_menu()


def student_withdrawal():
    student_name = input("Enter student name:")
    student_age = input("Enter student age: ")
    student_gender = input("Enter student gender: ")
    student_dob = input("Enter student date of birth: ")
    student_contact = input("Enter student contact information: ")
    student_reason = input("Enter reason student wishes to withdraw(change of interest,education expenses,unforeseen circumstances): ")
    student_doc = input("Documents submitted? (Submitted/ Not submitted): ")
    student_currentsemfees = input("Current semester fee settled? (Paid/Unpaid): ")
    with open("enrollmentproposal.txt", 'a') as file:
        file.write(
            f"{student_name}|{student_age}|{student_gender}|{student_dob}|{student_contact}|{student_reason}|{student_doc}|{student_currentsemfees}|Withdrawal\n")
    print("Student information added.")
    staff_menu()

def resource_input():
    # Collect user input
    resource_id = input("Enter resource ID (Ex: R001): ")
    resource_name = input("Enter name of resource: ")
    resource_quantity = input("Enter quantity of resource: ")
    resource_price = input("Enter price of one resource: ") # Unpacking

    # Read existing resources
    with open("resources.txt", "r") as file:
        resources = file.readlines()

    # Check for duplicate resource names
    if any(line.split("|")[1].strip() == resource_name for line in resources):
        print("There is already a resource of this name. Please try again.")
        staff_menu()
    else:
        # Append new resource to the file
        with open("resources.txt", 'a') as file:
            file.write(f"\n{resource_id}|{resource_name}|{resource_quantity}|{resource_price}")
        print("Resource information added.")
        staff_menu()


def student_records():
    print ("----------Student records----------")
    print ("1:Student registration")
    print ("2:Student withdrawal")
    print ("3:Back")
    choice_1 = int(input ("Choose the function you would like to use: "))

    if choice_1 == 1:
        student_registration()

    elif choice_1 == 2:
        student_withdrawal()

    elif choice_1 == 3:
        staff_menu()

    else:
        print("Invalid entry")


def timetable_management():
    print ("----------Timetable management----------")
    print("1.:Reschedule class")
    print("2.:Display timetables")
    print("3.:Back")
    choice_2 = int(input("Choose the function you would like to use: "))
    if choice_2 == 1:

        with open("studenttimetable.txt", "r") as file:
            lines = file.readlines()
            for line in lines:
                print(line.strip())

        class_code = input("Enter class code: ")
        class_name = input("Enter class name:")
        course_name = input("Enter course name: ")
        day = input("Enter day of class: ")
        start_time = input("Enter start time for class")
        end_time = input("Enter end time for class")

        updated = False

        for i in range(len(lines)):
            if lines[i].startswith(class_code):
                lines[i] = f"{class_code}|{class_name}|{course_name}|{day}|{start_time}|{end_time}\n"
                updated = True
                break

        if updated:
            with open("studenttimetable.txt.txt", 'w') as file:
                file.writelines(lines)
            print("Timetable updated successfully.")
        else:
            print("Timetable not found. Please try again.")

    elif choice_2 == 2:
        with open("timetable.txt", 'r') as file:
           lines = file.readlines()
           for line in lines:
               print(line.strip())

    elif choice_2 == 3:
        staff_menu()

    else:
        print("Invalid entry")

def resource_allocation():
    print("----------Resource Allocation----------")
    print("1.Add quantity of resources")
    print("2.Remove quantity of resources")
    print("3.Display all resources")
    print("4.Back")
    choice_3 = int(input("Choose the function you would like to use: "))

    if choice_3 == 1:
        resource_input()

    elif choice_3 == 2:
        try:
            with open("resources.txt", "r") as file:
                lines = file.readlines()
        except FileNotFoundError:
            lines = []  # If the file does not exist, treat it as an empty list
        # Display current resources
        if lines:
            print("\nCurrent Resources:")
            for line in lines:
                print(line.strip())
        else:
            print("\nNo resources found.")
        # Get input from the user
        resource_id = input("Enter resource ID (Ex: R001): ")
        resource_name = input("Enter name of resource: ")
        resource_quantity = input("Enter quantity of resource: ")
        resource_price = input("Enter price of one resource: ")  # Unpacking
        updated = False

        # Update resource if ID exists
        for i in range(len(lines)):
            if lines[i].startswith(resource_id + "|"):  # Ensuring an exact match
                lines[i] = f"{resource_id}|{resource_name}|{resource_quantity}|{resource_price}\n"
                updated = True
                break
        # Write back to file
        if updated:
            with open("resources.txt", 'w') as file:
                file.writelines(lines)
            print("Resource updated successfully.")
            staff_menu()
        else:
            print("Resource ID not found. Please try again.")
            staff_menu()

    elif choice_3 == 3:
        with open("resources.txt", 'r') as file:
           lines = file.readlines()
           for line in lines:
               print(line.strip())
        staff_menu()

    elif choice_3 == 4:
        staff_menu()

    else:
        print("Invalid entry")

def event_management():
    print("----------Event Management----------")
    print("1.Add event")
    print("2.Remove event")
    print("3.Display all events")
    print("4.Back")
    choice_4 = int(input("Choose the function you would like to use: "))

    if choice_4 == 1:
        event_id = input("Enter Event ID: ")
        event_name = input("Enter Event Name: ")
        event_date = input("Enter Event Date (DD-MM-YYYY): ")
        event_location = input("Enter Event Location: ")
        event_cost = input("Enter Event Cost: ")

        # Read existing events
        with open("events.txt", "r") as file:
            events = file.readlines()

        # Check if the event date already exists
        if any(event_date in event for event in events):
            print("There is already an event on this date. Please try again.")
        else:
            # Append the new event if the date is unique
            with open("events.txt", 'a') as file:
                file.write(f"{event_id}|{event_name}|{event_date}|{event_location}|{event_cost}\n")
            print("Event added successfully!")


    elif choice_4 == 2:
        #read all the records in the file
        print("The current record:")
        with open("events.txt", 'r') as file:
            lines = file.readlines()
            for line in lines:
                print(line.strip())

        #enter information that needs to be deleted
        name = input("\nPlease enter the event name('q' to exit): ")
        if name == 'q':
            exit()
        # if the input does not match any line in the file
        updated_lines = [line for line in lines if not line.startswith(name)]
        if len(updated_lines) == len(lines):
            print(f"Event '{name}' not found!")
            return
        #deletes the line based on the input
        with open("events.txt", "w") as file:
            file.write("".join(updated_lines).strip() + "\n")
        print(f"Deleted Event:{name}")


    elif choice_4 == 3:
        print("The current record:")
        with open("events.txt", 'r') as file:
            lines = file.readlines()
            for line in lines:
                print(line.strip())
    elif choice_4 == 5:
        staff_menu()

    else:
        print("Invalid entry")

# Generate chat file name according to IDs that are chatting
def get_chat_filename(user1, user2):
    return f"{user1}_{user2}.txt" if user1 < user2 else f"{user2}_{user1}.txt"

# Check if chat file exists
def check_chat_existence(filename):
    try:
        with open(filename, "r"):
            print("Chat found!\n")
            return True
    except FileNotFoundError:
        return False

# Display chat history
def view_chat(filename):
    try:
        with open(filename, "r") as file:
            print("\nChat History\n")
            print(file.read().strip() or "[No messages yet]")  # If chat file exists but no messages are sent
    except FileNotFoundError:
        print("Chat file not found!")

# Add more chats
def chat_more(filename, user1):
    try:
        with open(filename, "r") as file:
            print("\nChat History\n")
            print(file.read().strip() or "[No messages yet]")  # Display previous messages before adding new ones
    except FileNotFoundError:
        print("Chat file not found!")

    with open(filename, "a") as file:  # Open in append mode to add new messages
        while True:
            message = input("Enter message (or type 'q' to stop chatting): ").strip()
            if message.lower() == "q":
                print("Exiting chat...")
                return  # Exit function properly
            file.write(f"{user1} : {message}\n")

# Erase chat history
def erase_chat(filename):
    try:
        with open(filename, "r") as file:
            print("\nChat History\n")
            print(file.read().strip() or "[No messages yet]")
    except FileNotFoundError:
        print("Chat file not found!")
        return

    choice = input("Are you sure you want to erase your chat history? (Y/N): ").strip().upper()
    while True:
        if choice == "Y":
            with open(filename, "w") as file:
                file.write("")  # Clear file content
            print("Chat history erased.")
            communications()
        elif choice == "N":
            print("Exiting chat...")
            communications()
        else:
            print("Invalid option, try again.")
            choice = input("Are you sure you want to erase your chat history? (Y/N): ").strip().upper()
            communications()

# Function to check if an ID exists in any of the role files
def id_exists(user_id, teacher="teacher.txt", staff="staff.txt", admin="admin.txt"):
    files = [teacher, staff, admin]  # List of files to check
    for file in files:
        try:
            with open(file, "r") as f:
                lines = f.readlines()
                for line in lines:
                    id_data = line.strip().split("|")
                    if id_data[0] == user_id:
                        return True  # ID found
        except FileNotFoundError:
            continue  # If a file doesn't exist, move to the next one
    return False  # ID not found in any file

# Get sender and receiver info
def get_sender_receiver(teacher="teacher.txt", staff="staff.txt", admin="admin.txt"):
    while True:
        print("\n--- Obtaining Sender & Receiver Information ---")
        user1 = input("Enter your ID (or type 'q' to quit): ").strip()
        if user1.lower() == "q":
            print("Exiting...")
            communications()
        user2 = input("Who would you like to chat with? (Enter ID or type 'q' to quit): ").strip()
        if user2.lower() == "q":
            print("Exiting...")
            communications()

        if id_exists(user1, teacher, staff, admin) and id_exists(user2, teacher, staff, admin):
            print("Users verified! Entering chatroom...\n")
            chatroom_menu(user1, user2)  # Proceed to chat
        else:
            print("One or both user IDs do not exist. Please try again.")


# Chatroom menu (Loop added)
def chatroom_menu(user1, user2):
    filename = get_chat_filename(user1, user2)

    # Create a new chat if it doesn't exist
    if not check_chat_existence(filename):
        create = input("\nNo chat found. Would you like to create a new chat? (Y/N): ").strip().upper()
        if create == "Y":
            open(filename, "w").close()  # Creates empty file
            print("New chat created!")
        else:
            print("Chat creation cancelled. Returning to main menu...")
            communications()

    # Chatroom menu loop
    while True:
        print(
            "\n----------------------------- Welcome to Chatroom -----------------------------\n"
            "Please enter desired operation [1-4]:\n"
            "1. View chat\n2. Send a message\n3. Delete chat history\n4. Exit to main menu")

        while True:
            try:
                chatroom_menu_choice = int(input("Option: "))
                if 1 <= chatroom_menu_choice <= 4:
                    break  # Valid choice, exit loop
                else:
                    print("Invalid option, try again between 1-4 only.")
            except ValueError:
                print("Invalid input, enter a number.")

        if chatroom_menu_choice == 1:
            view_chat(filename)
        elif chatroom_menu_choice == 2:
            chat_more(filename, user1)
        elif chatroom_menu_choice == 3:
            erase_chat(filename)
        else:
            print("Returning to obtain sender receiver id...\n")
            return  # Exit back to `get_sender_receiver()`


def communications():
    print("----------Communication----------")
    print("1.Receive feedback")
    print("2.Make announcements")
    print ("3.Chatroom")
    choice_5 = int(input("Choose the function you would like to use: "))
    if choice_5 == 1:
        sender = input("Enter sender type: ")
        recipient = input("Enter recipient: ")
        message = input("Enter message: ")
        with open("feedback.txt", "a") as file:
            file.write(f"{sender}|{recipient}|{message}\n")
        print("Message sent successfully!")


    elif choice_5 == 2:
        announcement_title = input("Enter title of announcement: ")
        announcement_date = input("Enter date: ")
        announcement_content = input("Enter message: ")
        with open("announcement.txt", "a") as file:
            file.write(f"{announcement_title}|{announcement_date}|{announcement_content}\n")
            print(f"{announcement_title}|{announcement_date}|{announcement_content}")


    elif choice_5 == 3:
        get_sender_receiver()

def staff_menu():
    print ("----------STAFF MENU----------\n1:Student records\n2:Timetable Management\n3:Resource Allocation\n4:Event Management\n5:Communication\n6:Exit")

    # loop main menu until a desired input is received
    while True:
        try:
            opt = int(input("Welcome staff, Please choose the function you would like to use: "))
            if 1 <= opt <= 6:
                break  # exit loop and enter options
            else:
                print("invalid option, try again between 1-6 only")
        except ValueError:
            print("invalid input, enter an integer")

    # main staff menu choices
    if opt == 1:
        student_records()
    elif opt == 2:
        timetable_management()
    elif opt == 3:
        resource_allocation()
    elif opt == 4:
        event_management()
    elif opt == 5:
        communications()
    else:
        print("Thank you for using staff portal\nExiting program...")
        exit()

login_success, staff_id = staff_login()
if login_success:
    print(f"Welcome, {staff_id}!")
    staff_menu()
else:
    print("Login failed.")


