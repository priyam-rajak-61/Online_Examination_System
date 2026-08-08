import mysql.connector
from dotenv import dotenv_values

# Load Environment Variables
config = dotenv_values(".env")


def get_connection():
    try:
        connection = mysql.connector.connect(
            host=config["DB_HOST"],
            user=config["DB_USER"],
            password=config["DB_PASSWORD"],
            database=config["DB_NAME"]
        )

        if connection.is_connected():
            return connection

    except mysql.connector.Error as error:
        print(f"Database Error : {error}")
        return None