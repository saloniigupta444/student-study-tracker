def add_record():
    subject = input("Enter subject name: ")
    hours = input("Enter study hours: ")
    date = input("Enter date (DD-MM-YYYY): ")

    with open("study_log.txt", "a") as file:
        file.write(f"{date} | {subject} | {hours} hours\n")

    print("Study record saved successfully!")


def view_records():
    try:
        with open("study_log.txt", "r") as file:
            print("\n--- Study Records ---")
            print(file.read())
    except FileNotFoundError:
        print("No records found yet.")


while True:
    print("\n1. Add study record")
    print("2. View records")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_record()
    elif choice == "2":
        view_records()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
