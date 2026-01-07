import os

# Clears the console screen
def clear_screen():
    if os.name == "nt":
        os.system("cls")
    elif "TERM" in os.environ:
        os.system("clear")
    else:
        print("\n" * 100)

# List containing all available pet sitters and their details
pet_sitters = [
    {"ID": 1, "Name": "Anna", "Experience": "3 years", "Rating": 4.5, "pet_type": "dogs"},
    {"ID": 2, "Name": "Jonathan", "Experience": "1.5 years", "Rating": 4, "pet_type": "cats"},
    {"ID": 3, "Name": "Katrin", "Experience": "5 years", "Rating": 5, "pet_type": "dogs and cats"},
    {"ID": 4, "Name": "Erik", "Experience": "3.5 years", "Rating": 4, "pet_type": "dogs"},
    {"ID": 5, "Name": "Maria", "Experience": "2 years", "Rating": 4.5, "pet_type": "cats"}
]

# Prints a formatted header in the console
def print_header(title):
    print("\n" + "=" * 30)
    print(f"{title:45}")
    print("=" * 30)

# Displays all available pet sitters with their ID and name
def display_available_sitter_ids():
    print_header("AVAILABLE PET SITTERS")
    for sitter in pet_sitters:
        print("> ", sitter["ID"], "(", sitter["Name"], ")")
    print("=" * 30)

# Displays detailed information about a selected pet sistter
def display_sitter_profiles(sitter):
    print_header("PET SITTER PROFILES")
    print("ID          : ", sitter["ID"])
    print("Name        : ", sitter["Name"])
    print("Experience  :", sitter["Experience"])
    print("Rating      :", sitter["Rating"])
    print("Watches     :", sitter["pet_type"])
    print("=" * 30)

# Main function that allows the user to view pet sitter profiles
def view_pet_sitters_profiles():
    clear_screen()
    print_header("PET SITTER PROFILE VIEWER")
    while True:
        clear_screen()
        display_available_sitter_ids()
        user_input = input("\nEnter the ID of the profile you want to view (or type ""exit) > ").strip()

# Exit the program
        if user_input.lower() == "exit":
            print("Exiting profile viewing...")
            break

# Validate that the input is a number
        if not user_input.isdigit():
            print("❌ Invalid input, please enter valid ID > ")
            continue

        sitter_id = int(user_input)
        sitter_found = False

# Search for the selected pet sitter
        for sitter in pet_sitters:
            if sitter["ID"] == sitter_id:
                clear_screen()
                display_sitter_profiles(sitter)
                sitter_found = True
                break

# Handle case where no sitter is found
        if not sitter_found:
            print("\n⚠️ No pet sitter with that ID exists in the system.")

# Ask if the user wants to continue
        while True:
            choice = input("Would you like to view another sitters profile? (yes/no) > ").lower()
            if choice == "yes":
                break
            elif choice == "no":
                print("Exiting profile viewing, goodbye...")
                return
            else:
                print("Please enter yes or no.")

view_pet_sitters_profiles()