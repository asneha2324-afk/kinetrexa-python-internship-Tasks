def show_menu():
    print("\n--- Student Management System ---")
    print("1. Add Student (with Roll No)")
    print("2. View All Students")
    print("3. Delete Student (by Roll No)")
    print("4. Exit")

def main():
    # Dictionary use kar rahe hain: {roll_no: name}
    students = {}
    
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")
        
        # Logic to add a student
        if choice == '1':
            roll_no = input("Enter Roll Number: ")
            # Check if roll number already exists
            if roll_no in students:
                print("Error: Roll Number already exists!")
            else:
                name = input("Enter Student Name: ")
                students[roll_no] = name
                print(f"Student '{name}' added successfully!")
            
        # Logic to view all students
        elif choice == '2':
            print("\n--- Student Records ---")
            if not students:
                print("No records found.")
            else:
                print("Roll No | Name")
                print("----------------")
                for roll, name in students.items():
                    print(f"{roll} \t| {name}")
                    
        # Logic to delete student using Roll Number
        elif choice == '3':
            roll_no = input("Enter Roll Number to delete: ")
            if roll_no in students:
                removed_name = students.pop(roll_no)
                print(f"Record for {removed_name} (Roll: {roll_no}) deleted.")
            else:
                print("Error: Roll Number not found.")
                
        # Exit program
        elif choice == '4':
            print("Exiting program. Happy Coding!")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()