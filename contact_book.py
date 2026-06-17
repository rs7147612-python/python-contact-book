# Contact Book Application
# Features:
# 1. Add Contact
# 2. View Contacts
# 3. Search Contact
# 4. Delete Contact
# Skills Used:
# - Dictionaries
# - CRUD Operations

contacts = {}

# Add Contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")

    contacts[name] = phone
    print("✅ Contact added successfully!")

# View Contacts
def view_contacts():
    if not contacts:
        print("📂 No contacts found.")
    else:
        print("\n----- Contact List -----")
        for name, phone in contacts.items():
            print(f"Name: {name} | Phone: {phone}")

# Search Contact
def search_contact():
    name = input("Enter contact name to search: ")

    if name in contacts:
        print(f"📞 {name}'s Phone Number: {contacts[name]}")
    else:
        print("❌ Contact not found.")

# Delete Contact
def delete_contact():
    name = input("Enter contact name to delete: ")

    if name in contacts:
        del contacts[name]
        print("🗑️ Contact deleted successfully!")
    else:
        print("❌ Contact not found.")

# Main Program
while True:
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("Thank you for using Contact Book!")
        break

    else:
        print("❌ Invalid choice! Please try again.")
