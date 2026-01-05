import json
import os

FILE_NAME = "contacts.json"

# Load contacts from file
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save contacts to file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add new contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("✅ Contact added successfully!")

# View all contacts
def view_contacts(contacts):
    if not contacts:
        print("📭 No contacts found.")
        return

    print("\n📒 Contact List:")
    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("Name :", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])

# Edit name by phone number
def edit_name_by_phone(contacts):
    phone = input("Enter phone number to edit name: ")
    found = False

    for contact in contacts:
        if contact["phone"] == phone:
            print("\nContact Found!")
            print("Current Name:", contact["name"])
            new_name = input("Enter new name: ")
            contact["name"] = new_name
            save_contacts(contacts)
            print("✏️ Name updated successfully!")
            found = True
            break

    if not found:
        print("❌ Contact not found.")

# Delete contact by phone number
def delete_contact(contacts):
    phone = input("Enter phone number to delete contact: ")
    found = False

    for contact in contacts:
        if contact["phone"] == phone:
            contacts.remove(contact)
            save_contacts(contacts)
            print("🗑️ Contact deleted successfully!")
            found = True
            break

    if not found:
        print("❌ Contact not found.")

# Main program
def main():
    contacts = load_contacts()

    while True:
        print("\n📞 Contact Management System")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Edit Name")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            edit_name_by_phone(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("👋 Exiting program. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

# Run the program
main()
