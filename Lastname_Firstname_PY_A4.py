while True:
    print("\nStudent Record Menu")
    print("1 - Add Student Record")
    print("2 - View Saved Records")
    print("3 - Delete Student")
    print("4 - Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")

        with open("students.txt", "a", encoding="utf-8") as file:
            file.write("Name: " + name + "\n")
            file.write("Grade: " + grade + "\n\n")

        print("Record saved successfully.")

    elif choice == "2":
        try:
            with open("students.txt", "r", encoding="utf-8") as file:
                content = file.read().strip()

                if content:
                    print("\nSaved Records:")
                    print(content)
                else:
                    print("No records found yet.")
        except FileNotFoundError:
            print("No records found yet.")

    elif choice == "3":
        delete_name = input("Enter student name to delete: ").strip().lower()
        found = False

        try:
            with open("students.txt", "r", encoding="utf-8") as file:
                records = file.read().strip().split("\n\n")

            with open("students.txt", "w", encoding="utf-8") as file:
                for record in records:
                    lines = record.split("\n")
                    if len(lines) >= 2 and lines[0].replace("Name: ", "").strip().lower() == delete_name:
                        found = True
                    elif record.strip():
                        file.write(record + "\n\n")

            if found:
                print("Student record deleted successfully.")
            else:
                print("Student not found.")
        except FileNotFoundError:
            print("No records found yet.")

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")
