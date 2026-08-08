from dotenv import dotenv_values
from admin.dashboard import admin_dashboard

config = dotenv_values(".env")


def admin_login():

    while True:

        print("\n" + "=" * 43)
        print("             ADMIN LOGIN")
        print("=" * 43)

        username = input("Enter Username : ")
        password = input("Enter Password : ")

        admin_username = config["ADMIN_USERNAME"]
        admin_password = config["ADMIN_PASSWORD"]

        if username == admin_username and password == admin_password:

            print("\nLogin Successful!")
            input("\nPress Enter To Continue...")

            admin_dashboard()
            break

        else:

            print("\nInvalid Username or Password!")

            choice = input("\nTry Again? (Y/N) : ").upper()

            if choice == "N":
                break
            