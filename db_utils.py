import mysql.connector
import os


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root"),
        database=os.getenv("DB_NAME", "school"),
    )


def save_to_db(school_obj):
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = (
            "INSERT INTO student (firstname, lastname, studentnumber, mathnumber) "
            "VALUES (%s, %s, %s, %s)"
        )
        values = (
            school_obj.firstname,
            school_obj.lastname,
            school_obj.studentnumber,
            school_obj.mathnumber,
        )
        cursor.execute(query, values)
        conn.commit()
        print("✅ داده با موفقیت ذخیره شد!")
    except mysql.connector.Error as err:
        print(f"❌ خطا: {err}")
    finally:
        if cursor is not None:
            try:
                cursor.close()
            except Exception:
                pass
        if conn is not None:
            try:
                conn.close()
            except Exception:
                pass


def get_all_students():
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM student"
        cursor.execute(query)
        rows = cursor.fetchall()
        print("🎓 لیست دانش‌آموزها:")
        for row in rows:
            print(
                f"ID: {row[0]} | {row[1]} {row[2]} | Student No: {row[3]} | Math: {row[4]}"
            )
    except mysql.connector.Error as err:
        print(f"❌ خطا: {err}")
    finally:
        if cursor is not None:
            try:
                cursor.close()
            except Exception:
                pass
        if conn is not None:
            try:
                conn.close()
            except Exception:
                pass
