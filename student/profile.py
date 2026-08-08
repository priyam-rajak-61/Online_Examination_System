from database import get_connection


def student_profile(student):

    print("\n" + "=" * 45)
    print("         MY PROFILE")
    print("=" * 45)

    print(f"Student ID : {student['student_id']}")
    print(f"Name       : {student['first_name']} {student['last_name']}")
    print(f"Email      : {student['email']}")
    print(f"Mobile     : {student['mobile']}")
    print(f"Password   : {student['password']}")
    print(f"Created_at : {student['created_at']}")

    input("\nPress Enter To Continue...")