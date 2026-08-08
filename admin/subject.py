from database import get_connection


def add_subject():

    while True:

        print("\n" + "=" * 45)
        print("              ADD SUBJECT")
        print("=" * 45)

        subject_name = input("Enter Subject Name : ").strip()

        while True:

            print("\n" + "=" * 45)
            print("            REVIEW SUBJECT")
            print("=" * 45)

            print(f"Subject Name : {subject_name}")

            print("\n1. Confirm Save")
            print("2. Edit Subject Name")
            print("3. Cancel")

            print("=" * 45)

            choice = input("Enter Your Choice : ")

            if choice == "1":

                if subject_name == "":

                    print("\nSubject Name Cannot Be Empty!")
                    input("\nPress Enter To Continue...")
                    break

                connection = get_connection()

                if connection is None:

                    print("\nDatabase Connection Failed!")
                    input("\nPress Enter To Continue...")
                    return

                try:

                    cursor = connection.cursor()

                    query = """
                    SELECT *
                    FROM subjects
                    WHERE subject_name = %s
                    """

                    cursor.execute(query, (subject_name,))

                    if cursor.fetchone():

                        print("\nSubject Already Exists!")

                    else:

                        query = """
                        INSERT INTO subjects(subject_name)
                        VALUES(%s)
                        """

                        cursor.execute(query, (subject_name,))
                        connection.commit()

                        print("\nSubject Added Successfully!")

                except Exception as error:

                    print(f"\nError : {error}")

                finally:

                    cursor.close()
                    connection.close()

                input("\nPress Enter To Continue...")
                return

            elif choice == "2":

                subject_name = input("\nEnter Subject Name : ").strip()

            elif choice == "3":

                print("\nSubject Adding Cancelled.")
                input("\nPress Enter To Continue...")
                return

            else:

                print("\nInvalid Choice!")
                input("\nPress Enter To Continue...")

from database import get_connection


def view_subjects():

    print("\n" + "=" * 45)
    print("            VIEW SUBJECTS")
    print("=" * 45)

    connection = get_connection()

    if connection is None:
        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        query = """
        SELECT subject_id, subject_name
        FROM subjects
        ORDER BY subject_id
        """

        cursor.execute(query)

        subjects = cursor.fetchall()

        if not subjects:

            print("\nNo Subjects Found!")

        else:

            print(f"\n{'ID':<10}{'Subject Name'}")
            print("-" * 35)

            for subject in subjects:

                print(f"{subject[0]:<10}{subject[1]}")

    except Exception as error:

        print(error)

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")

def update_subject():

    print("\n" + "=" * 45)
    print("           UPDATE SUBJECT")
    print("=" * 45)

    view_subjects()

    connection = get_connection()

    if connection is None:
        return

    try:

        cursor = connection.cursor()

        subject_id = input("\nEnter Subject ID : ")

        cursor.execute(
            "SELECT * FROM subjects WHERE subject_id=%s",
            (subject_id,)
        )

        subject = cursor.fetchone()

        if subject is None:

            print("\nSubject Not Found!")
            input("\nPress Enter To Continue...")
            return

        new_name = input("Enter New Subject Name : ").strip()

        cursor.execute(
            "UPDATE subjects SET subject_name=%s WHERE subject_id=%s",
            (new_name, subject_id)
        )

        connection.commit()

        print("\nSubject Updated Successfully!")

    except Exception as error:

        print(error)

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")


def delete_subject():

    print("\n" + "=" * 45)
    print("           DELETE SUBJECT")
    print("=" * 45)

    view_subjects()

    connection = get_connection()

    if connection is None:
        return

    try:

        cursor = connection.cursor()

        subject_id = input("\nEnter Subject ID : ")

        cursor.execute(
            "SELECT * FROM subjects WHERE subject_id=%s",
            (subject_id,)
        )

        subject = cursor.fetchone()

        if subject is None:

            print("\nSubject Not Found!")
            input("\nPress Enter To Continue...")
            return

        confirm = input("\nAre You Sure? (Y/N) : ").upper()

        if confirm == "Y":

            cursor.execute(
                "DELETE FROM subjects WHERE subject_id=%s",
                (subject_id,)
            )

            connection.commit()

            print("\nSubject Deleted Successfully!")

        else:

            print("\nDelete Cancelled!")

    except Exception as error:

        print(error)

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")