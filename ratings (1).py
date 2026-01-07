import os
import time

pet_sitters = [
    {"ID": 1, "Name": "Anna", "Rating": 3, "rating_count": 1},
    {"ID": 2, "Name": "Jonathan", "Rating": 0, "rating_count": 0},
    {"ID": 3, "Name": "Katrin", "Rating": 5, "rating_count": 2},
]

pet_owners = [
    {"ID": 1, "Name": "Emma", "Rating": 2, "rating_count": 2},
    {"ID": 2, "Name": "Erik", "Rating": 4, "rating_count": 1},
    {"ID": 3, "Name": "Johan", "Rating": 0, "rating_count": 0},
]

sitter_questions = [
    "How easy was communication before and during the sitting?",
    "How fair was the pricing of the sitter?",
    "How well were expectations met?",
    "Would you recommend this sitter to others?"
]

owner_questions = [
    "How easy was communication before and during the sitting?",
    "How clear were the care instructions provided?",
    "How was the experience with the pet during the sitting?",
    "Would you recommend this owner to others?"
]

# Prints header with input title
def header(title):
    print(f"\n--- {title} ---")

# Prints all sitters
def show_sitters():
    print(f"\n--- Pet Sitters ---")
    for i in pet_sitters:
        print(
            "ID:", i["ID"],
            "| Name:", i["Name"],
            "| Rating:", f"{i['Rating']}"
        )

# Prints all owners
def show_owners():
    print(f"\n--- Pet Owners ---")
    for i in pet_owners:
        print(
            "ID:", i["ID"],
            "| Name:", i["Name"],
            "| Rating:", f"{i['Rating']}"
        )

# Find user by input ID
def find_by_id(group, id):
    for i in group:
        if i["ID"] == id:
            return i
    return None

# Asks rating of input question
def ask_rating(question):
    while True:
        rating = input(question + " (0 to 5) > ")
        if rating.isdigit() and 0 <= int(rating) <= 5:
            return int(rating)
        print("Invalid input. Enter a number between 0 and 5.")

# Updates rating of the user
def update_rating(profile, new_rating):
    total = profile["Rating"] * profile["rating_count"]
    profile["rating_count"] += 1
    profile["Rating"] = (total + new_rating) / profile["rating_count"]

# Rating logic
def rate(group, group_name):
    os.system("cls")
    # Displays IDs of input group
    if group_name == "sitter":
        show_sitters()
    else:
        show_owners()

    user_input = input("\nEnter the ID you want to rate (or type exit) > ").lower()
    if user_input == "exit":
        return

    # Checks if input is numerical
    if not user_input.isdigit():
        input("Invalid ID. Press Enter to continue...")
        return

    # Fetch profile by ID
    profile = find_by_id(group, int(user_input))
    if not profile:
        input("No profile with that ID. Press Enter to continue...")
        return

    os.system("cls")
    header("Rating " + profile["Name"])

    # Print sitter questions if input group is sitters, otherwise print owner questions
    if group_name == "sitter":
        questions = sitter_questions
    else:
        questions = owner_questions

    # Calculate and update scores
    scores = 0
    for i in questions:
        scores += ask_rating(i)
    update_rating(profile, scores / 4)

    print("\nRating submitted successfully, going back to start.")
    time.sleep(2)

def main():
    while True:
        os.system("cls")
        show_sitters()
        show_owners()

        print("\n1) Rate sitter")
        print("2) Rate owner")
        print("exit) Quit")

        choice = input("\n> ").lower()

        if choice == "1":
            rate(pet_sitters, "sitter")
        elif choice == "2":
            rate(pet_owners, "owner")
        elif choice == "exit":
            os.system("cls")
            print("Goodbye.")
            break
        else:
            os.system("cls")
            print("Invalid option, Going back to start")
            time.sleep(2)
main()