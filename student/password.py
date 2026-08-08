from database import get_connection


def change_password(student):

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        current_password = input("Current Password : ")

        if current_password != student["password"]:

            print("\nCurrent Password Incorrect!")
            input("\nPress Enter To Continue...")
            return

        new_password = input("New Password : ")

        confirm_password = input("Confirm Password : ")

        if new_password != confirm_password:

            print("\nPassword Not Matched!")
            input("\nPress Enter To Continue...")
            return

        query = """
        UPDATE students
        SET password = %s
        WHERE student_id = %s
        """

        cursor.execute(query, (new_password, student["student_id"]))

        connection.commit()

        # Login করা student dictionary-ও Update করে দিচ্ছি
        student["password"] = new_password

        print("\nPassword Changed Successfully!")

    except Exception as error:

        print(error)

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()

    input("\nPress Enter To Continue...")