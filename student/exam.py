from database import get_connection
import time

def start_exam(student):

    print("\n" + "=" * 45)
    print("              START EXAM")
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

            print("\nNo Subject Available!")
            input("\nPress Enter To Continue...")
            return

        print("\nAvailable Subjects\n")

        for subject in subjects:

            print(f"{subject[0]}. {subject[1]}")

        print()

        subject_id = input("Enter Subject ID : ")

        cursor.execute(
            """
            SELECT *
            FROM subjects
            WHERE subject_id = %s
            """,
            (subject_id,)
        )

        subject = cursor.fetchone()

        if subject is None:

            print("\nInvalid Subject ID!")
            input("\nPress Enter To Continue...")
            return

        print(f"\nSubject Selected : {subject[1]}")
        input("\nPress Enter To Start Exam...")

        show_questions(student, int(subject_id))

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()


def show_questions(student, subject_id):

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            question_id,
            question,
            option_a,
            option_b,
            option_c,
            option_d,
            correct_answer
        FROM questions
        WHERE subject_id = %s
        ORDER BY RAND()
        """

        cursor.execute(query, (subject_id,))

        questions = cursor.fetchall()

        if not questions:

            print("\nNo Questions Available For This Subject!")
            input("\nPress Enter To Continue...")
            return

        total_questions = len(questions)

        correct_answers = 0
        question_number = 1

        exam_time = 300
        start_time = time.time()

        for question in questions:
            elapsed_time = int(time.time() - start_time)
            remaining_time = exam_time - elapsed_time
            if remaining_time <= 0:

                print("\nTime Over!")
                print("Exam Submitted Automatically.")
                break

            minutes = remaining_time // 60
            seconds = remaining_time % 60
            print(f"\nTime Left : {minutes:02d}:{seconds:02d}")

            print("\n" + "=" * 50)
            print(f"Question {question_number} of {total_questions}")
            print("=" * 50)

            print(question["question"])
            print()

            print(f"A. {question['option_a']}")
            print(f"B. {question['option_b']}")
            print(f"C. {question['option_c']}")
            print(f"D. {question['option_d']}")

            while True:

                answer = input("\nYour Answer (A/B/C/D) : ").upper().strip()

                if answer in ["A", "B", "C", "D"]:
                    break

                print("\nInvalid Choice! Please Enter A, B, C or D.")

            if answer == question["correct_answer"]:

                correct_answers += 1

            question_number += 1

        wrong_answers = total_questions - correct_answers

        percentage = round((correct_answers / total_questions) * 100, 2)

        if percentage >= 40:
            result = "PASS"
        else:
            result = "FAIL"

        print("\n" + "=" * 50)
        print("              EXAM RESULT")
        print("=" * 50)

        print(f"Total Questions : {total_questions}")
        print(f"Correct Answers : {correct_answers}")
        print(f"Wrong Answers   : {wrong_answers}")
        print(f"Percentage      : {percentage}%")
        print(f"Result          : {result}")

        insert_query = """
        INSERT INTO results
        (
            student_id,
            subject_id,
            total_questions,
            correct_answers,
            wrong_answers,
            score,
            result_status
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s)
        """

        values = (
            student["student_id"],
            subject_id,
            total_questions,
            correct_answers,
            wrong_answers,
            percentage,
            result
        )

        cursor.execute(insert_query, values)

        connection.commit()

        print("\nResult Saved Successfully!")

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()

    input("\nPress Enter To Continue...")