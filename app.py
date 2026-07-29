from flask import Flask, render_template, request, jsonify, session, redirect, send_file

from chatbot import get_bot_response
from appointment import book_appointment
from database import (
    create_database,
    save_chat,
    save_patient,
    get_all_patients,
    get_all_appointments,
    get_chat_history,
    search_patient,
    update_patient,
    get_patient_by_id,
    delete_patient,
    total_patients,
    total_chats,
    total_smokers,
    total_diabetes
)

from report import generate_pdf



app = Flask(__name__)

app.secret_key = "dental_implant_project"


# Create database
create_database()


# =========================
# HOME PAGE
# =========================

@app.route("/")
def home():

    return render_template("home.html")



# =========================
# REGISTRATION PAGE
# =========================

@app.route("/register_page")
def register_page():

    return render_template("registration.html")



# =========================
# REGISTER PATIENT
# =========================

@app.route("/register", methods=["POST"])
def register():

    name = request.form["name"]
    age = int(request.form["age"])
    smoking = request.form["smoking"]
    diabetes = request.form["diabetes"]

    save_patient(
        name,
        age,
        smoking,
        diabetes
    )

    return render_template(
        "index.html",
        patient_name=name
    )



# =========================
# CHATBOT RESPONSE
# =========================

@app.route("/get_response", methods=["POST"])
def get_response():

    user_message = request.json["message"]


    # Appointment booking start

    if "appointment" in user_message.lower() or "book" in user_message.lower():

        session["booking"] = True
        session["date"] = None

        return jsonify({

            "response":
            "📅 Please enter your preferred appointment date (DD-MM-YYYY)."

        })


    # Appointment date

    if session.get("booking") and session.get("date") is None:

        session["date"] = user_message

        return jsonify({

            "response":
            "🕒 Please enter your preferred appointment time (Example: 10:30 AM)."

        })


    # Appointment time

    if session.get("booking") and session.get("date"):

        date = session["date"]
        time = user_message


        response = book_appointment(
            date,
            time
        )


        session.pop("booking")
        session.pop("date")


        return jsonify({

            "response": response

        })



    # Normal chatbot

    response = get_bot_response(user_message)


    save_chat(
        user_message,
        response
    )


    return jsonify({

        "response": response

    })



# =========================
# ADMIN DASHBOARD
# =========================

@app.route("/admin")
def admin():

    patients = get_all_patients()

    appointments = get_all_appointments()

    chats = get_chat_history()


    return render_template(

        "admin.html",

        patients=patients,

        appointments=appointments,

        chats=chats,

        patient_count=total_patients(),

        chat_count=total_chats(),

        smoker_count=total_smokers(),

        diabetes_count=total_diabetes()

    )



# =========================
# SEARCH PATIENT
# =========================

@app.route("/search")
def search():

    name = request.args.get("name")


    patients = search_patient(name)

    appointments = get_all_appointments()

    chats = get_chat_history()


    return render_template(

        "admin.html",

        patients=patients,

        appointments=appointments,

        chats=chats

    )



# =========================
# EDIT PATIENT
# =========================

@app.route("/edit/<int:patient_id>", methods=["GET", "POST"])
def edit_patient(patient_id):


    if request.method == "POST":


        name = request.form["name"]

        age = int(request.form["age"])

        smoking = request.form["smoking"]

        diabetes = request.form["diabetes"]



        update_patient(

            patient_id,

            name,

            age,

            smoking,

            diabetes

        )


        return redirect("/admin")



    patient = get_patient_by_id(patient_id)


    return render_template(

        "edit_patient.html",

        patient=patient

    )



# =========================
# DELETE PATIENT
# =========================

@app.route("/delete/<int:patient_id>")
def delete(patient_id):

    delete_patient(patient_id)

    return redirect("/admin")



# =========================
# GENERATE PDF REPORT
# =========================

@app.route("/report/<int:patient_id>")
def report(patient_id):

    patient = get_patient_by_id(patient_id)


    filename = generate_pdf(patient)


    return send_file(

        filename,

        as_attachment=True

    )






    




# =========================
# RUN SERVER
# =========================

if __name__ == "__main__":

    app.run(debug=True)