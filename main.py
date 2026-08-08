from admin.login import admin_login
from student.registration import register_student
from student.login import login_student


def main():

    while True:

        print("\n" + "=" * 43)
        print("      ONLINE EXAMINATION SYSTEM")
        print("=" * 43)

        print("1. Admin Login")
        print("2. Student Registration")
        print("3. Student Login")
        print("4. Exit")

        print("=" * 43)

        choice = input("Enter Your Choice : ")

        if choice == "1":
            admin_login()

        elif choice == "2":
            register_student()

        elif choice == "3":
            login_student()

        elif choice == "4":
            print("\nThank You For Using Online Examination System.")
            break

        else:
            print("\nInvalid Choice!")
            input("\nPress Enter To Continue...")


if __name__ == "__main__":
    main()