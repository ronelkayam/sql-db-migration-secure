import os
import pyodbc
from dotenv import load_dotenv

# טעינת המשתנים מקובץ ה-.env לתוך זיכרון המערכת
load_dotenv()


def run_migrations():
    # 1. שליפת המשתנים ממשתני הסביבה
    server = os.getenv('DB_SERVER')
    database = os.getenv('DB_NAME')
    username = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')

    # בניית מחרוזת חיבור
    conn_str = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"UID={username};"
        f"PWD={password};"
    )

    try:
        # 2. התחברות לבסיס הנתונים
        print(f"Connecting to server: {server}...")
        conn = pyodbc.connect(conn_str)
        conn.autocommit = True
        cursor = conn.cursor()

        # 3. מציאת נתיב הסקריפטים (נתיב יחסי חכם)
        base_dir = os.path.dirname(os.path.abspath(__file__))
        script_path = os.path.join(base_dir, '..', 'db_scripts')

        # קריאת הקבצים לפי סדר אלפביתי
        scripts = sorted([f for f in os.listdir(script_path) if f.endswith('.sql')])

        for script in scripts:
            print(f"Executing {script}...")
            full_path = os.path.join(script_path, script)

            # 4. פתיחת הקובץ עם קידוד utf-8 כדי למנוע שגיאות charmap
            with open(full_path, 'r', encoding='utf-8') as f:
                sql_command = f.read()
                cursor.execute(sql_command)

        print("✅ Migration completed successfully!")

    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if 'conn' in locals():
            conn.close()


if __name__ == "__main__":
    run_migrations()