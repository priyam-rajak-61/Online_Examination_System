from database import get_connection


def view_students():

    print("\n" + "=" * 80)
    print("                           VIEW STUDENTS")
    print("=" * 80)

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        query = """
        SELECT
            student_id,
            first_name,
            last_name,
            email,
            mobile
        FROM students
        ORDER BY student_id
        """

        cursor.execute(query)

        students = cursor.fetchall()

        if not students:

            print("\nNo Students Found!")

        else:

            print(f"{'ID':<5}{'Name':<25}{'Email':<30}{'Mobile'}")
            print("-" * 80)

            for student in students:

                name = f"{student[1]} {student[2]}"

                print(
                    f"{student[0]:<5}"
                    f"{name:<25}"
                    f"{student[3]:<30}"
                    f"{student[4]}"
                )

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()

    input("\nPress Enter To Continue...")

def search_student():

    print("\n" + "=" * 45)
    print("          SEARCH STUDENT")
    print("=" * 45)

    keyword = input("Enter Student ID / Name / Email : ").strip()

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        query = """
        SELECT
            student_id,
            first_name,
            last_name,
            email
        FROM students
        WHERE
            student_id LIKE %s
            OR first_name LIKE %s
            OR last_name LIKE %s
            OR email LIKE %s
        ORDER BY student_id
        """

        values = (
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%"
        )

        cursor.execute(query, values)

        students = cursor.fetchall()

        if not students:

            print("\nNo Student Found!")

        else:

            print("\n" + "-" * 70)
            print(f"{'ID':<5}{'Name':<25}{'Email'}")
            print("-" * 70)

            for student in students:

                name = f"{student[1]} {student[2]}"

                print(
                    f"{student[0]:<5}"
                    f"{name:<25}"
                    f"{student[3]}"
                )

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()

    input("\nPress Enter To Continue...")