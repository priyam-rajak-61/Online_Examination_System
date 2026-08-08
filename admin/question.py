from database import get_connection


def add_question():

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        print("\n" + "=" * 45)
        print("             ADD QUESTION")
        print("=" * 45)

        cursor.execute("""
        SELECT subject_id, subject_name
        FROM subjects
        ORDER BY subject_id
        """)

        subjects = cursor.fetchall()

        if not subjects:

            print("\nNo Subjects Found!")
            input("\nPress Enter To Continue...")
            return

        print("\nAvailable Subjects\n")

        for subject in subjects:

            print(f"{subject[0]}. {subject[1]}")

        print()

        subject_id = input("Enter Subject ID : ")

        cursor.execute(
            "SELECT * FROM subjects WHERE subject_id=%s",
            (subject_id,)
        )

        if cursor.fetchone() is None:

            print("\nInvalid Subject ID!")
            input("\nPress Enter To Continue...")
            return

        question = input("\nEnter Question : ")

        option_a = input("Option A : ")
        option_b = input("Option B : ")
        option_c = input("Option C : ")
        option_d = input("Option D : ")

        while True:

            correct_answer = input("Correct Answer (A/B/C/D) : ").upper()

            if correct_answer in ["A", "B", "C", "D"]:
                break

            print("Please Enter Only A, B, C or D.")

        print("\n" + "=" * 45)
        print("          REVIEW QUESTION")
        print("=" * 45)

        print(f"Subject ID : {subject_id}")
        print(f"Question   : {question}")
        print(f"A : {option_a}")
        print(f"B : {option_b}")
        print(f"C : {option_c}")
        print(f"D : {option_d}")
        print(f"Answer : {correct_answer}")

        print("\n1. Save")
        print("2. Cancel")

        print("=" * 45)

        choice = input("Enter Your Choice : ")

        if choice == "1":

            query = """
            INSERT INTO questions
            (
                subject_id,
                question,
                option_a,
                option_b,
                option_c,
                option_d,
                correct_answer
            )
            VALUES(%s,%s,%s,%s,%s,%s,%s)
            """

            values = (
                subject_id,
                question,
                option_a,
                option_b,
                option_c,
                option_d,
                correct_answer
            )

            cursor.execute(query, values)

            connection.commit()

            print("\nQuestion Added Successfully!")

        else:

            print("\nQuestion Adding Cancelled!")

    except Exception as error:

        print(error)

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")


def view_questions():

    print("\n" + "=" * 80)
    print("                           VIEW QUESTIONS")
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
            q.question_id,
            s.subject_name,
            q.question,
            q.option_a,
            q.option_b,
            q.option_c,
            q.option_d,
            q.correct_answer
        FROM questions q
        INNER JOIN subjects s
        ON q.subject_id = s.subject_id
        ORDER BY q.question_id
        """

        cursor.execute(query)

        questions = cursor.fetchall()

        if not questions:

            print("\nNo Questions Found!")

        else:

            for question in questions:

                print("-" * 80)
                print(f"Question ID : {question[0]}")
                print(f"Subject     : {question[1]}")
                print(f"Question    : {question[2]}")
                print(f"A. {question[3]}")
                print(f"B. {question[4]}")
                print(f"C. {question[5]}")
                print(f"D. {question[6]}")
                print(f"Answer      : {question[7]}")
                print("-" * 80)

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")

def update_question():

    print("\n" + "=" * 45)
    print("           UPDATE QUESTION")
    print("=" * 45)

    view_questions()

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        question_id = input("\nEnter Question ID : ")

        query = """
        SELECT *
        FROM questions
        WHERE question_id = %s
        """

        cursor.execute(query, (question_id,))

        question = cursor.fetchone()

        if question is None:

            print("\nQuestion Not Found!")
            input("\nPress Enter To Continue...")
            return

        print("\nLeave Blank If You Don't Want To Change.\n")

        new_question = input(f"Question [{question[2]}] : ").strip()
        option_a = input(f"Option A [{question[3]}] : ").strip()
        option_b = input(f"Option B [{question[4]}] : ").strip()
        option_c = input(f"Option C [{question[5]}] : ").strip()
        option_d = input(f"Option D [{question[6]}] : ").strip()
        answer = input(f"Correct Answer [{question[7]}] : ").upper().strip()

        if new_question == "":
            new_question = question[2]

        if option_a == "":
            option_a = question[3]

        if option_b == "":
            option_b = question[4]

        if option_c == "":
            option_c = question[5]

        if option_d == "":
            option_d = question[6]

        if answer == "":
            answer = question[7]

        while answer not in ["A", "B", "C", "D"]:

            print("\nAnswer Must Be A, B, C or D.")
            answer = input("Correct Answer : ").upper().strip()

        update_query = """
        UPDATE questions
        SET
            question=%s,
            option_a=%s,
            option_b=%s,
            option_c=%s,
            option_d=%s,
            correct_answer=%s
        WHERE question_id=%s
        """

        values = (
            new_question,
            option_a,
            option_b,
            option_c,
            option_d,
            answer,
            question_id
        )

        cursor.execute(update_query, values)

        connection.commit()

        print("\nQuestion Updated Successfully!")

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")

def delete_question():

    print("\n" + "=" * 45)
    print("           DELETE QUESTION")
    print("=" * 45)

    view_questions()

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        question_id = input("\nEnter Question ID : ")

        query = """
        SELECT *
        FROM questions
        WHERE question_id = %s
        """

        cursor.execute(query, (question_id,))

        question = cursor.fetchone()

        if question is None:

            print("\nQuestion Not Found!")
            input("\nPress Enter To Continue...")
            return

        print("\nQuestion Details")
        print("-" * 45)
        print(f"Question : {question[2]}")
        print(f"A : {question[3]}")
        print(f"B : {question[4]}")
        print(f"C : {question[5]}")
        print(f"D : {question[6]}")
        print(f"Answer : {question[7]}")
        print("-" * 45)

        confirm = input("\nAre You Sure You Want To Delete? (Y/N) : ").upper()

        if confirm == "Y":

            delete_query = """
            DELETE FROM questions
            WHERE question_id = %s
            """

            cursor.execute(delete_query, (question_id,))
            connection.commit()

            print("\nQuestion Deleted Successfully!")

        else:

            print("\nDelete Cancelled!")

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")