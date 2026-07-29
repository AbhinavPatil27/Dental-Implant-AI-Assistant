from database import save_appointment, get_latest_patient


def book_appointment(date, time):

    patient = get_latest_patient()

    if patient is None:
        return "No patient found. Please register first."

    name = patient[0]

    save_appointment(name, date, time)

    return f"""
✅ Appointment Booked Successfully!

👤 Patient : {name}
📅 Date : {date}
🕒 Time : {time}

Thank you for booking your appointment.
"""