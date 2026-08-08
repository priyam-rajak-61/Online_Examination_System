from database import get_connection

def register_student():

    student = {}

    while True:

        print("\n" + "=" * 43)
        print("      STUDENT REGISTRATION")
        print("=" * 43)

        student["first_name"] = input("Enter First Name : ")
        student["last_name"] = input("Enter Last Name  : ")
        student["email"] = input("Enter Email      : ")
        student["mobile"] = input("Enter Mobile No. : ")
        student["password"] = input("Enter Password   : ")

        while True:

            print("\n" + "=" * 43)
            print("        REVIEW INFORMATION")
            print("=" * 43)

            print(f"First Name : {student['first_name']}")
            print(f"Last Name  : {student['last_name']}")
            print(f"Email      : {student['email']}")
            print(f"Mobile No. : {student['mobile']}")
            print(f"Password   : {(student['password'])}")

            print("=" * 43)
            print("6. Confirm Registration")
            print("7. Cancel Registration")
            print("8. Edit Information")
            print("=" * 43)

            choice = input("Enter Your Choice : ")

            if choice == "6":

                save_student(student)
                return

            elif choice == "7":

                print("\nRegistration Cancelled.")
                input("\nPress Enter To Continue...")
                return

            elif choice == "8":

                edit_information(student)

            else:

                print("\nInvalid Choice!")
def edit_information(student):

    while True:

        print("\n" + "=" * 43)
        print("        EDIT INFORMATION")
        print("=" * 43)

        print("1. First Name")
        print("2. Last Name")
        print("3. Email")
        print("4. Mobile Number")
        print("5. Password")
        print("6. Back")
        print("7. Edit All Information")

        print("=" * 43)

        choice = input("Enter Your Choice : ")

        if choice == "1":

            print(f"\nCurrent First Name : {student['first_name']}")
            student["first_name"] = input("Enter New First Name : ")

            print("\n First Name Updated Successfully!")
            return

        elif choice == "2":

            print(f"\nCurrent Last Name : {student['last_name']}")
            student["last_name"] = input("Enter New Last Name : ")

            print("\n Last Name Updated Successfully!")
            return

        elif choice == "3":

            print(f"\nCurrent Email : {student['email']}")
            student["email"] = input("Enter New Email : ")

            print("\n Email Updated Successfully!")
            return

        elif choice == "4":

            print(f"\nCurrent Mobile Number : {student['mobile']}")
            student["mobile"] = input("Enter New Mobile Number : ")

            print("\n Mobile Number Updated Successfully!")
            return

        elif choice == "5":

            student["password"] = input("Enter New Password : ")

            print("\n Password Updated Successfully!")
            return

        elif choice == "6":

            return

        elif choice == "7":

            print("\nRe-enter All Information\n")

            student["first_name"] = input("Enter First Name : ")
            student["last_name"] = input("Enter Last Name  : ")
            student["email"] = input("Enter Email      : ")
            student["mobile"] = input("Enter Mobile No. : ")
            student["password"] = input("Enter Password   : ")

            print("\n Information Updated Successfully!")
            return

        else:

            print("\n Invalid Choice! Please Try Again.")
def save_student(student):

    connection = get_connection()

    if connection is None:
        print("\n Database Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        # Check Duplicate Email
        query = "SELECT * FROM students WHERE email = %s"
        cursor.execute(query, (student["email"],))

        if cursor.fetchone():

            print("\n Email Already Registered!")
            input("\nPress Enter To Continue...")
            return

        # Check Duplicate Mobile Number
        query = "SELECT * FROM students WHERE mobile = %s"
        cursor.execute(query, (student["mobile"],))

        if cursor.fetchone():

            print("\n Mobile Number Already Registered!")
            input("\nPress Enter To Continue...")
            return

        # Insert Student
        query = """
        INSERT INTO students
        (first_name, last_name, email, mobile, password)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            student["first_name"],
            student["last_name"],
            student["email"],
            student["mobile"],
            student["password"]
        )

        cursor.execute(query, values)
        connection.commit()

        print("\n===========================================")
        print("      REGISTRATION SUCCESSFUL")
        print("===========================================")

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()

        input("\nPress Enter To Continue...")