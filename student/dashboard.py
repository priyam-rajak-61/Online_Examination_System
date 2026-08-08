from student.exam import start_exam
from student.result import view_result
from student.profile import student_profile
from student.password import change_password
def student_dashboard(student):

    while True:

        print("\n" + "=" * 43)
        print("         STUDENT DASHBOARD")
        print("=" * 43)

        print(f"Welcome, {student['first_name']} {student['last_name']}")

        print("\n1. Start Exam")
        print("2. View Result")
        print("3. My Profile")
        print("4. Logout")

        print("=" * 43)

        choice = input("Enter Your Choice : ")

        if choice == "1":
            start_exam(student)

        elif choice == "2":
            view_result(student)

        elif choice == "3":
            student_profile(student)

        elif choice == "4":
            change_password(student)
   
        elif choice == "5":
            print("\nLogout Successful!")
            input("\nPress Enter To Continue...")
            break

        else:
            print("\nInvalid Choice!")
            input("\nPress Enter To Continue...")