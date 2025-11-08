# models.py
import mysql.connector
from config import DB_CONFIG

def get_connection():
    """Return a new MySQL connection using DB_CONFIG."""
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    """
    Ensure the database and results table exist.
    Uses CREATE ... IF NOT EXISTS and prints warnings instead of crashing.
    """
    cfg = DB_CONFIG.copy()
    dbname = cfg.pop('database', None)

    # create database if not exists (connect without database)
    try:
        conn = mysql.connector.connect(**cfg)
        cur = conn.cursor()
        if dbname:
            cur.execute(f"CREATE DATABASE IF NOT EXISTS `{dbname}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        conn.commit()
        cur.close()
        conn.close()
    except mysql.connector.Error as e:
        print("Warning (creating DB):", e)

    # create table if not exists
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_name VARCHAR(100) NOT NULL,
            roll_no VARCHAR(50) NOT NULL,
            subject VARCHAR(100) NOT NULL,
            marks INT NOT NULL,
            max_marks INT NOT NULL DEFAULT 100,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB;
        """)
        conn.commit()
        cur.close()
        conn.close()
    except mysql.connector.Error as e:
        print("Warning (creating table):", e)

def add_result(student_name, roll_no, subject, marks, max_marks=100):
    """Insert a single result row and return last insert id."""
    conn = get_connection()
    cur = conn.cursor()
    sql = "INSERT INTO results (student_name, roll_no, subject, marks, max_marks) VALUES (%s,%s,%s,%s,%s)"
    cur.execute(sql, (student_name, roll_no, subject, marks, max_marks))
    conn.commit()
    last_id = cur.lastrowid
    cur.close()
    conn.close()
    return last_id

def get_all_results():
    """Return all result rows as list of dicts."""
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM results ORDER BY created_at DESC")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def get_results_by_roll(roll_no):
    """Return all rows for a given roll number."""
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM results WHERE roll_no=%s ORDER BY subject", (roll_no,))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def update_result(result_id, marks, max_marks=100):
    """Update marks for a result row by id."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE results SET marks=%s, max_marks=%s WHERE id=%s", (marks, max_marks, result_id))
    conn.commit()
    cur.close()
    conn.close()

def delete_result(result_id):
    """Delete a result row by id."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM results WHERE id=%s", (result_id,))
    conn.commit()
    cur.close()
    conn.close()
