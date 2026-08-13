from flask import Flask, render_template, request, redirect, session
from db import conn, cursor

app = Flask(__name__)
app.secret_key = "hospital_secret_key"


# ---------------- LOGIN ----------------

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        cursor.execute(
            "SELECT * FROM admin WHERE username=%s AND password=%s",
            (username, password)
        )

        admin = cursor.fetchone()

        if admin:
            session["admin"] = username
            return redirect("/dashboard")
        else:
            return "Invalid Username or Password"

    return render_template("login.html")


# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect("/")


# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect("/")

    cursor.execute("SELECT COUNT(*) AS total FROM patients")
    patient_count = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM doctors")
    doctor_count = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM appointments")
    appointment_count = cursor.fetchone()["total"]

    return render_template(
        "dashboard.html",
        patient_count=patient_count,
        doctor_count=doctor_count,
        appointment_count=appointment_count
    )
# ---------------- PATIENTS ----------------

@app.route("/patients")
def patients():

    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()

    return render_template(
        "patients.html",
        patients=patients
    )


@app.route("/add_patient", methods=["GET", "POST"])
def add_patient():

    if request.method == "POST":

        name = request.form["name"]
        age = int(request.form["age"])
        gender = request.form["gender"]
        phone = request.form["phone"]
        disease = request.form["disease"]

        cursor.execute(
            """
            INSERT INTO patients
            (name,age,gender,phone,disease)
            VALUES(%s,%s,%s,%s,%s)
            """,
            (name, age, gender, phone, disease)
        )

        conn.commit()

        return redirect("/patients")

    return render_template("add_patient.html")


@app.route("/edit_patient/<int:id>", methods=["GET", "POST"])
def edit_patient(id):

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        phone = request.form["phone"]
        disease = request.form["disease"]

        cursor.execute(
            """
            UPDATE patients
            SET
            name=%s,
            age=%s,
            gender=%s,
            phone=%s,
            disease=%s
            WHERE patient_id=%s
            """,
            (name, age, gender, phone, disease, id)
        )

        conn.commit()

        return redirect("/patients")

    cursor.execute(
        "SELECT * FROM patients WHERE patient_id=%s",
        (id,)
    )

    patient = cursor.fetchone()

    return render_template(
        "edit_patient.html",
        patient=patient
    )


@app.route("/delete_patient/<int:id>")
def delete_patient(id):

    cursor.execute(
        "DELETE FROM patients WHERE patient_id=%s",
        (id,)
    )

    conn.commit()

    return redirect("/patients")


@app.route("/search_patient", methods=["GET"])
def search_patient():

    keyword = request.args.get("keyword", "")

    cursor.execute(
        """
        SELECT * FROM patients
        WHERE name LIKE %s
        """,
        ("%" + keyword + "%",)
    )

    patients = cursor.fetchall()

    return render_template(
        "patients.html",
        patients=patients
    )


# ---------------- DOCTORS ----------------

@app.route("/doctors")
def doctors():

    cursor.execute("SELECT * FROM doctors")

    doctors = cursor.fetchall()

    return render_template(
        "doctor.html",
        doctors=doctors
    )


@app.route("/add_doctor", methods=["GET", "POST"])
def add_doctor():

    if request.method == "POST":

        name = request.form["name"]
        specialization = request.form["specialization"]
        phone = request.form["phone"]

        cursor.execute(
            """
            INSERT INTO doctors
            (name,specialization,phone)
            VALUES(%s,%s,%s)
            """,
            (name, specialization, phone)
        )

        conn.commit()

        return redirect("/doctors")

    return render_template("add_doctor.html")

@app.route('/edit_doctor/<int:id>', methods=['GET', 'POST'])
def edit_doctor(id):

    if request.method == 'POST':

        name = request.form['name']
        specialization = request.form['specialization']
        phone = request.form['phone']

        cursor.execute(
            """
            UPDATE doctors
            SET
            name=%s,
            specialization=%s,
            phone=%s
            WHERE doctor_id=%s
            """,
            (name, specialization, phone, id)
        )

        conn.commit()

        return redirect('/doctors')

    cursor.execute(
        "SELECT * FROM doctors WHERE doctor_id=%s",
        (id,)
    )

    doctor = cursor.fetchone()

    return render_template(
        "edit_doctor.html",
        doctor=doctor
    )

@app.route('/delete_doctor/<int:id>')
def delete_doctor(id):

    cursor.execute(
        "DELETE FROM doctors WHERE doctor_id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/doctors')

@app.route("/search_doctor", methods=["GET"])
def search_doctor():

    keyword = request.args.get("keyword", "")

    cursor.execute(
        """
        SELECT * FROM doctors
        WHERE name LIKE %s
        """,
        ("%" + keyword + "%",)
    )

    doctors = cursor.fetchall()

    return render_template(
        "doctor.html",
        doctors=doctors
    )


# ---------------- APPOINTMENTS ----------------

@app.route("/appointments")
def appointments():

    cursor.execute("""

    SELECT

    appointments.appointment_id,
    patients.name AS patient_name,
    doctors.name AS doctor_name,
    appointment_date,
    appointment_time,
    status

    FROM appointments

    JOIN patients

    ON appointments.patient_id=patients.patient_id

    JOIN doctors

    ON appointments.doctor_id=doctors.doctor_id

    """)

    appointments = cursor.fetchall()

    return render_template(
        "appointments.html",
        appointments=appointments
    )


@app.route("/add_appointment", methods=["GET", "POST"])
def add_appointment():

    if request.method == "POST":

        patient_id = request.form["patient_id"]
        doctor_id = request.form["doctor_id"]
        appointment_date = request.form["appointment_date"]
        appointment_time = request.form["appointment_time"]

        cursor.execute(
            """
            INSERT INTO appointments
            (
            patient_id,
            doctor_id,
            appointment_date,
            appointment_time,
            status
            )
            VALUES(%s,%s,%s,%s,%s)
            """,
            (
                patient_id,
                doctor_id,
                appointment_date,
                appointment_time,
                "Booked"
            )
        )

        conn.commit()

        return redirect("/appointments")

    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()

    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()

    return render_template(
        "add_appointment.html",
        patients=patients,
        doctors=doctors
    )


# ---------------- BILLING ----------------

@app.route("/billing")
def billing():

    cursor.execute("""
        SELECT
            bills.bill_id,
            patients.name AS patient_name,
            bills.amount,
            bills.bill_date
        FROM bills
        LEFT JOIN patients
        ON bills.patient_id = patients.patient_id
    """)

    bills = cursor.fetchall()

    return render_template(
        "billing.html",
        bills=bills
    )

@app.route("/generate_bill", methods=["GET", "POST"])
def generate_bill():

    if request.method == "POST":

        patient_id = request.form["patient_id"]
        amount = request.form["amount"]
        bill_date = request.form["bill_date"]

        cursor.execute(
            """
            INSERT INTO bills
            (patient_id, amount, bill_date)
            VALUES (%s, %s, %s)
            """,
            (patient_id, amount, bill_date)
        )

        conn.commit()

        return redirect("/billing")

    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()

    return render_template(
        "generate_bill.html",
        patients=patients
    )

# ---------------- RUN ----------------

if __name__ == "__main__":
    app.run(debug=True)