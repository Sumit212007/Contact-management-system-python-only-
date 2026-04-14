import json
import os

FILE_NAME = "contacts.json"


# ── Load contacts from file ──
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


# ── Save contacts to file ──
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# ── Add new contact ──
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    contacts = load_contacts()

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact saved successfully!\n")


# ── Show all contacts ──
def show_contacts():
    contacts = load_contacts()

    if not contacts:
        print("No contacts found.\n")
        return

    print("\n--- All Contacts ---")
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} | {c['phone']} | {c['email']}")
    print()


# ── Search contact ──
def search_contact():
    name = input("Enter name to search: ").lower()
    contacts = load_contacts()

    found = False

    for c in contacts:
        if name in c["name"].lower():
            print(f"Found: {c['name']} | {c['phone']} | {c['email']}")
            found = True

    if not found:
        print("No contact found.\n")


# ── Main Menu ──
def main():
    while True:
        print("\n===== CONTACT MANAGER =====")
        print("1. Add Contact")
        print("2. Show All Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            show_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again!")


if __name__ == "__main__":
    main()