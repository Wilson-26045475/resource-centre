# ============================================================
# Resource Centre System
# ============================================================


# Code smell: these single-letter names obscure what each item list contains.
MENU_MIN = 0 
MENU_MAX = 5 
TYPE_CAMERA = 1 
TYPE_LAPTOP = 2 
AVAILABLE = "Yes" 
LOANED = "No"

cameras = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
laptops = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]

def print_header(message):
    print("") 
    print("==============================================")

    print(message) 
    print("==============================================")


def count_available(items): 
    count = 0 
    for item in items: 
        if item[2] == "Yes": count = count + 1 
    return count

def menu():
    choice = -1
    # valid choices are 0 to 5 (0 = Quit)
    while not MENU_MIN <= choice <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        choice = int(input("Enter your choice > "))
        if not 0 <= choice <= 5:
            print("Invalid choice, please enter again.\n")
    return choice

def add_item():
    print_header("Add an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")

    item_type = int(input("Enter option to select item type > "))

    if item_type == 1:
        tag = input("Enter asset tag > ")
        desc = input("Enter description > ")
        cameras.append([tag, desc, "Yes", ""])
        print("Digital camera added.")
    elif item_type == 2:
        tag = input("Enter asset tag > ")
        desc = input("Enter description > ")
        laptops.append([tag, desc, "Yes", ""])
        print("Laptop added.")
    else:
        print("Invalid item type.")


def display_items():
    print_header("Display available items")

    for item in cameras:
        if item[2] == "Yes":
            print(item[0], item[1])

    for item in laptops:
        if item[2] == "Yes":
            print(item[0], item[1])


def loan_item():
    print_header("Loan an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")

    item_type = int(input("Enter option to select item type > "))

    if item_type == 1:
        items = cameras
        name = "Camera"
    elif item_type == 2:
        items = laptops
        name = "Laptop"
    else:
        print("Invalid item type.")
        return

    for item in items:
        if item[2] == "Yes":
            print(item[0], item[1])

    tag = input("Enter asset tag >")
    due_date = input("Enter due date > ")

    for item in items:
        if item[0] == tag and item[2] == "Yes":
            item[2] = "No"
            item[3] = due_date
            print(name, tag, "loaned out.")
            return

    print("Item not found or is already loaned out.")


def return_item():
    print_header("Return an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")

    item_type = int(input("Enter option to select item type >"))

    if item_type == 1:
        items = cameras
        name = "Camera"
    elif item_type == 2:
        items = laptops
        name = "Laptop"
    else:
        print("Invalid item type.")
        return

    tag = input("Enter asset tag > ")

    for item in items:
        if item[0] == tag and item[2] == "No":
            item[2] = "Yes"
            item[3] = ""
            print(name, tag, "returned.")
            return

    print("Item not found or is already available.")


def display_counts():
    print("Cameras available:", count_available(cameras))
    print("Laptops available:", count_available(laptops))


def go():
    choice = menu()

    while choice != 0:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()

        choice = menu()

    print("Good bye.")

go()