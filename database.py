import sqlite3


def create_database():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    # ---------------- Chat History Table ----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            bot_response TEXT
        )
    """)

    # ---------------- Patients Table ----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            smoking_status TEXT,
            diabetes TEXT
        )
    """)

    # ---------------- Appointments Table ----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT,
            appointment_date TEXT,
            appointment_time TEXT
        )
    """)

    conn.commit()
    conn.close()


# ---------------- Save Chat ----------------
def save_chat(user_message, bot_response):

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chat_history(user_message, bot_response) VALUES (?, ?)",
        (user_message, bot_response)
    )

    conn.commit()
    conn.close()


# ---------------- Save Patient ----------------
def save_patient(name, age, smoking, diabetes):

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO patients(name, age, smoking_status, diabetes) VALUES (?, ?, ?, ?)",
        (name, age, smoking, diabetes)
    )

    conn.commit()
    conn.close()


# ---------------- Get Latest Patient ----------------
def get_latest_patient():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, age, smoking_status, diabetes
        FROM patients
        ORDER BY id DESC
        LIMIT 1
    """)

    patient = cursor.fetchone()

    conn.close()

    return patient


# ---------------- Save Appointment ----------------
def save_appointment(name, date, time):

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO appointments(
            patient_name,
            appointment_date,
            appointment_time
        )
        VALUES (?, ?, ?)
        """,
        (name, date, time)
    )

    conn.commit
    # ---------------- Get All Patients ----------------
def get_all_patients():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM patients
        ORDER BY id DESC
    """)

    patients = cursor.fetchall()

    conn.close()

    return patients


# ---------------- Get All Appointments ----------------
def get_all_appointments():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM appointments
        ORDER BY id DESC
    """)

    appointments = cursor.fetchall()

    conn.close()

    return appointments


# ---------------- Get Chat History ----------------
def get_chat_history():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM chat_history
        ORDER BY id DESC
    """)

    chats = cursor.fetchall()

    conn.close()

    return chats
# ---------------- Search Patient ----------------

def search_patient(name):

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
        WHERE name LIKE ?
    """, ('%' + name + '%',))

    patients = cursor.fetchall()

    conn.close()

    return patients
# ---------------- Update Patient ----------------

def update_patient(patient_id, name, age, smoking, diabetes):

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE patients
        SET name = ?, age = ?, smoking_status = ?, diabetes = ?
        WHERE id = ?
    """, (name, age, smoking, diabetes, patient_id))

    conn.commit()
    conn.close()
    # ---------------- Get Patient By ID ----------------

def get_patient_by_id(patient_id):

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE id=?",
        (patient_id,)
    )

    patient = cursor.fetchone()

    conn.close()

    return patient
# ---------------- Delete Patient ----------------

def delete_patient(patient_id):

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE id=?",
        (patient_id,)
    )

    conn.commit()
    conn.close()
    # ---------------- Dashboard Statistics ----------------

def total_patients():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM patients")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def total_chats():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM chat_history")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def total_smokers():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM patients
        WHERE smoking_status='Yes'
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


def total_diabetes():

    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM patients
        WHERE diabetes='Yes'
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total