# 🏥 Hospital Management System

A web-based Hospital Management System built using **Python Flask, MySQL, HTML, CSS, and JavaScript**.

The system helps hospital administrators manage patients, doctors, appointments, and billing through a simple web interface.

## ✨ Features

- 🔐 Admin Login
- 📊 Dashboard
- 👤 Patient Management
  - Add Patient
  - View Patients
  - Edit Patient
  - Delete Patient
- 👨‍⚕️ Doctor Management
  - Add Doctor
  - View Doctors
  - Edit Doctor
- 📅 Appointment Management
  - Book Appointment
  - View Appointments
- 💳 Billing Management
- 🎨 Modern glassmorphism user interface
- 🏥 Hospital-themed background
- 📱 Responsive design

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database |
| HTML | Page structure |
| CSS | User interface |
| Jinja2 | Dynamic HTML templates |

## 📂 Project Structure

```text
hospital_management_system/
│
├── app.py
├── db.py
├── .gitignore
├── README.md
│
├── static/
│   ├── style.css
│   ├── login.css
│   └── hospital.png
│
└── templates/
    ├── login.html
    ├── dashboard.html
    ├── patients.html
    ├── add_patient.html
    ├── edit_patient.html
    ├── doctor.html
    ├── add_doctor.html
    ├── edit_doctor.html
    ├── appointments.html
    ├── add_appointment.html
    └── billing.html
