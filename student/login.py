from database import get_connection
from student.dashboard import student_dashboard

def login_student():

    print("\n" + "=" * 43)
    print("           STUDENT LOGIN")
    print("=" * 43)

    email = input("Enter Email    : ")
    password = input("Enter Password : ")

    connection = get_connection()

    if connection is None:
        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT *
        FROM students
        WHERE email = %s
        AND password = %s
        """

        values = (email, password)

        cursor.execute(query, values)

        student = cursor.fetchone()

        if student:

            print("\nLogin Successful")
            input("\nPress Enter To Continue...")
            student_dashboard(student)
                        

        else:

            print("\nInvalid Email or Password!")
            input("\nPress Enter To Continue...")

    except Exception as error:

        print(error)

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()