# Clinic Appointment System (Django & SQLite)

A simple, beginner-friendly **Clinic Appointment Management System** built with **Django** and **SQLite**, featuring CRUD operations, Authentication, Role-Based Access Control (RBAC), and a clean medical theme.

---

## Features

- **Authentication**: Sign Up, Login, and Logout using Django's built-in `User` model.
- **Role-Based Access Control (RBAC)**:
  - **Patient**: Book appointments, view and edit their own appointments (status defaults to `Pending`).
  - **Doctor**: View all appointments and update appointment status (`Pending`, `Confirmed`, `Completed`, `Cancelled`).
  - **Admin**: Full access — view, edit, update status, and delete appointments.
- **Simple CRUD Operations**: Easy-to-read function-based views (`appointment_list`, `appointment_create`, `appointment_update`, `appointment_delete`).
- **Clean UI & Navigation**: Shared `base.html` navbar with role badge and responsive `style.css` theme.

---

## Tech Stack

- **Backend**: Python, Django
- **Database**: SQLite (`db.sqlite3`)
- **Frontend**: HTML, CSS (Django Templates)

---

## Project Structure

```text
├── appointments/
│   ├── static/appointments/style.css
│   ├── templates/appointments/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── form.html
│   │   ├── login.html
│   │   └── signup.html
│   ├── admin.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── myproject/
│   ├── settings.py
│   └── urls.py
├── .gitignore
├── manage.py
└── README.md
```

---

## How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/enoughsudhanshu/clinic_system.git
   cd clinic_system
   ```

2. **Create and activate virtual environment**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install Django**
   ```bash
   pip install django
   ```

4. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. Open your browser at `http://127.0.0.1:8000/`

---

## Run Tests

```bash
python manage.py test appointments
```
