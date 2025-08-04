def add_contact(name, phone):
    with open("contacts.txt", "a") as f:
        f.write(f"{name},{phone}\n")

def view_contacts():
    with open("contacts.txt", "r") as f:
        for line in f:
            name, phone = line.strip().split(",")
            print(f"Name: {name}, Phone: {phone}")

while True:
    print("\n1. Add Contact\n2. View Contacts\n3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        n = input("Name: ")
        p = input("Phone: ")
        add_contact(n, p)
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        break
