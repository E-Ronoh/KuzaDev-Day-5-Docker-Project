from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

# Database settings from environment variables
DB_HOST = os.environ.get("DB_HOST", "database")
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "Day5Root123!")
DB_NAME = os.environ.get("DB_NAME", "day5db")


@app.route("/")
def home():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        cursor = connection.cursor()

        # Create a students table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                course VARCHAR(100)
            )
        """)

        # Insert sample student records
        cursor.execute("""
            INSERT INTO students (id, name, course)
            VALUES
            (1, 'Edith Ronoh', 'Information Systems and Technology'),
            (2, 'John Doe', 'Computer Science')
            ON DUPLICATE KEY UPDATE name = VALUES(name)
        """)

        connection.commit()

        # Retrieve student records
        cursor.execute("SELECT id, name, course FROM students")
        students = cursor.fetchall()

        # Display records on the webpage
        output = """
        <h1>Python Flask + Docker + MySQL</h1>
        <h2>Successfully connected to MySQL!</h2>
        <h3>Student Records</h3>
        <table border="1" cellpadding="8">
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Course</th>
            </tr>
        """

        for student in students:
            output += f"""
            <tr>
                <td>{student[0]}</td>
                <td>{student[1]}</td>
                <td>{student[2]}</td>
            </tr>
            """

        output += "</table>"

        cursor.close()
        connection.close()

        return output

    except mysql.connector.Error as error:
        return f"<h1>Database connection error</h1><p>{error}</p>", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
