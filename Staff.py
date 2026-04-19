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
            return
        elif choice == "N":
            print("Exiting chat...")
            return
        else:
            print("Invalid option, try again.")
            choice = input("Are you sure you want to erase your chat history? (Y/N): ").strip().upper()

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
            return  # Stop the function

        user2 = input("Who would you like to chat with? (Enter ID or type 'q' to quit): ").strip()
        if user2.lower() == "q":
            print("Exiting...")
            return  # Stop the function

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
            return  # Go back to main menu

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

# Start the program
get_sender_receiver()
