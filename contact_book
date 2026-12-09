contacts = {}


def add_contact():
    name = input("Enter name: ").strip()
    if name in contacts:
        print("Contact already exists. Use update instead.")
        return
    phone = input("Enter phone number: ").strip()
    contacts[name] = phone
    print(f"Contact '{name}' added.")


def search_contact():
    name = input("Enter name to search: ").strip()
    if name in contacts:
        print(f"{name} : {contacts[name]}")
    else:
        print("Contact not found.")


def update_contact():
    name = input("Enter name to update: ").strip()
    if name in contacts:
        contacts[name] = input("Enter new phone number: ").strip()
        print("Contact updated.")
    else:
        print("Contact not found.")


def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print("Contact deleted.")
    else:
        print("Contact not found.")


def view_contacts():
    if not contacts:
        print("Contact book is empty.")
        return
    print("\n--- All Contacts ---")
    for name, phone in contacts.items():
        print(f"{name:<20} {phone}")


def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add\n2. Search\n3. Update\n4. Delete\n5. View all\n6. Exit")
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            view_contacts()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
