from admin.question import add_question
from admin.student import (view_students,search_student)
from admin.result import view_results
from database import get_connection
from admin.subject import (
    add_subject,
    view_subjects,
    update_subject,
    delete_subject
)

from admin.question import (
    add_question,
    view_questions,
    update_question,
    delete_question
)

def dashboard_statistics():

    connection = get_connection()

    if connection is None:
        return 0, 0, 0, 0

    try:

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM students")
        total_students = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM subjects")
        total_subjects = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM questions")
        total_questions = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM results")
        total_results = cursor.fetchone()[0]

        return (
            total_students,
            total_subjects,
            total_questions,
            total_results
        )

    except Exception:

        return 0, 0, 0, 0

    finally:

        if connection.is_connected():
            cursor.close()
            connection.close()



def admin_dashboard():

    while True:

        print("\n" + "=" * 43)
        print("          ADMIN DASHBOARD")
        print("=" * 43)

        students, subjects, questions, results = dashboard_statistics()

        print(f"\nTotal Students    : {students}")
        print(f"Total Subjects    : {subjects}")
        print(f"Total Questions   : {questions}")
        print(f"Total Exams       : {results}")
        print()

        print("1. Add Subject")
        print("2. View Subjects")
        print("3. Update Subject")
        print("4. Delete Subject")
        print()

        print("5. Add Question")
        print("6. View Questions")
        print("7. Update Question")
        print("8. Delete Question")
        print()

        print("9. View Students")
        print("10. View Results")
        print("11. Logout")

        print("=" * 43)

        choice = input("Enter Your Choice : ")

        if choice == "1":
            add_subject()

        elif choice == "2":
            view_subjects()

        elif choice == "3":
            update_subject()

        elif choice == "4":
            delete_subject()

        elif choice == "5":
            add_question()

        elif choice == "6":
            view_questions()

        elif choice == "7":
            update_question()
            
        elif choice == "8":
            delete_question()

        elif choice == "9":
            view_students()

        elif choice == "10":
            search_student()

        elif choice == "11":
            view_results()
            
        elif choice == "12":
            print("\nLogout Successful!")
            input("\nPress Enter To Continue...")
            break

        else:
            print("\nInvalid Choice!")
            input("\nPress Enter To Continue...")