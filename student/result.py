from database import get_connection


def view_result(student):

    print("\n" + "=" * 70)
    print("                      MY RESULTS")
    print("=" * 70)

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        query = """
        SELECT
            s.subject_name,
            r.total_questions,
            r.correct_answers,
            r.wrong_answers,
            r.score,
            r.exam_date
        FROM results r
        INNER JOIN subjects s
        ON r.subject_id = s.subject_id
        WHERE r.student_id = %s
        ORDER BY r.exam_date DESC
        """

        cursor.execute(query, (student["student_id"],))

        results = cursor.fetchall()

        if not results:

            print("\nNo Results Found!")

        else:

            print(f"\nStudent Name : {student['first_name']} {student['last_name']}\n")

            print("-" * 70)
            print(f"{'Subject':<15}{'Correct':<10}{'Wrong':<10}{'Score':<10}{'Date'}")
            print("-" * 70)

            for result in results:

                print(
                    f"{result[0]:<15}"
                    f"{result[2]:<10}"
                    f"{result[3]:<10}"
                    f"{str(result[4]) + '%':<10}"
                    f"{result[5]}"
                )

            print("-" * 70)

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        cursor.close()
        connection.close()

    input("\nPress Enter To Continue...")