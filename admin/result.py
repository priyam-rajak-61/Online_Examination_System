from database import get_connection


def view_results():

    print("\n" + "=" * 110)
    print("                                   VIEW RESULTS")
    print("=" * 110)

    connection = get_connection()

    if connection is None:

        print("\nDatabase Connection Failed!")
        input("\nPress Enter To Continue...")
        return

    try:

        cursor = connection.cursor()

        query = """
        SELECT
            s.first_name,
            s.last_name,
            sub.subject_name,
            r.total_questions,
            r.correct_answers,
            r.wrong_answers,
            r.score,
            r.exam_date
        FROM results r

        INNER JOIN students s
        ON r.student_id = s.student_id

        INNER JOIN subjects sub
        ON r.subject_id = sub.subject_id

        ORDER BY r.exam_date DESC
        """

        cursor.execute(query)

        results = cursor.fetchall()

        if not results:

            print("\nNo Results Found!")

        else:

            print(f"{'Student':<25}{'Subject':<15}{'Correct':<10}{'Wrong':<10}{'Score':<10}{'Exam Date'}")
            print("-" * 110)

            for result in results:

                student_name = f"{result[0]} {result[1]}"

                print(
                    f"{student_name:<25}"
                    f"{result[2]:<15}"
                    f"{result[4]:<10}"
                    f"{result[5]:<10}"
                    f"{str(result[6])+'%':<10}"
                    f"{result[7]}"
                )

    except Exception as error:

        print(f"\nError : {error}")

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()

    input("\nPress Enter To Continue...")