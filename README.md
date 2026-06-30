# Clinic Management & Appointment System

A desktop-based clinic administration application built with Python and Tkinter. The system allows an administrator to log in, register patients, assess appointment priority based on symptoms, calculate consultation fees, view the patient queue, and track total revenue.

## Overview

This project is a simple Clinic Management and Appointment System designed for small clinics, school projects, or beginner-level desktop application demonstrations. It uses an in-memory data structure to store patient appointments during a running session.

The application includes:

- Admin login screen
- Dashboard overview
- Patient registration form
- Symptom-based triage classification
- Billing and insurance calculation
- Active patient queue table
- Revenue summary
- Sidebar navigation

## Technologies Used

- Python 3
- Tkinter
- ttk widgets
- Python standard library only

No external packages are required.

## Project Structure

```text
clinic-management-system/
├── Pasted code(1).py
└── README.md
```

> You may rename `Pasted code(1).py` to something cleaner such as `clinic_app.py` before running or submitting the project.

## Features

### 1. Admin Login

The application begins with an admin login screen.

Default demo PIN:

```text
2007
```

Only users who enter the correct PIN can access the dashboard.

### 2. Dashboard

The dashboard displays:

- Number of patients in the active queue
- Total revenue collected or pending
- Patient queue records in a table

The dashboard also includes sidebar navigation for moving between the main sections of the system.

### 3. Patient Registration

The registration form collects:

- First name
- Last name
- Age
- Gender
- Symptoms
- Doctor name
- Appointment date
- Appointment time
- Medical insurance status

After submission, the system validates the input and creates a new appointment record.

### 4. Symptom-Based Triage

The system classifies patients into priority levels based on the symptoms entered.

High priority symptoms include:

- Chest pain
- Accident
- Cough
- Difficulty breathing

Medium priority symptoms include:

- Fever
- Pain
- Vomiting

Any other symptom is treated as low priority.

Priority levels:

```text
🔴 HIGH PRIORITY
🟠 MEDIUM PRIORITY
🟢 LOW PRIORITY
```

### 5. Billing Calculation

The base consultation fee is:

```text
Le500.00
```

The system applies:

- 10% senior discount for patients aged 60 and above
- 50% insurance coverage if medical insurance is selected

Example billing logic:

```text
Final Amount = Base Fee - Senior Discount - Insurance Coverage
```

### 6. Patient Queue

Each registered patient is added to the queue table with:

- Reference token
- Patient name
- Age
- Priority level
- Assigned doctor
- Schedule
- Amount due

### 7. Revenue Summary

The revenue summary shows:

- Total revenue
- Number of active patients
- Average fee per patient

## How to Run the Project

### Step 1: Install Python

Make sure Python 3 is installed on your computer.

Check your Python version:

```bash
python --version
```

or:

```bash
python3 --version
```

### Step 2: Open the Project Folder

Place the Python file in a folder, then open that folder in your terminal or code editor.

### Step 3: Run the Application

If the file is still named `Pasted code(1).py`, run:

```bash
python "Pasted code(1).py"
```

If you rename it to `clinic_app.py`, run:

```bash
python clinic_app.py
```

### Step 4: Log In

Use the demo admin PIN:

```text
2007
```

## Requirements

This project uses Tkinter, which usually comes pre-installed with Python.

For Linux users, you may need to install Tkinter manually:

```bash
sudo apt-get install python3-tk
```

Windows and macOS installations of Python usually include Tkinter by default.

## Important Notes

This project is suitable for demonstration and learning purposes, but it is not yet ready for real clinic deployment.

Current limitations:

- Patient records are not saved permanently.
- Data disappears when the application is closed.
- The admin PIN is hardcoded in the source code.
- Appointment reference numbers are randomly generated and may repeat.
- Date and time fields are not fully validated.
- The SMS notification shown in the success message is only simulated.
- There is no database connection.
- There is no user role management.
- Patient gender is collected but not stored in the final patient queue record.

## Recommended Improvements

To make the system stronger and more realistic, consider adding:

- SQLite or MySQL database storage
- Proper user authentication
- Unique appointment reference generation
- Date and time validation
- Search and filter for patient records
- Edit and delete appointment options
- Doctor management module
- Patient medical history module
- Export records to PDF or Excel
- Real SMS or email notification integration
- Better separation of code into multiple files

## Suggested Future Folder Structure

For a cleaner project, the code can later be organized like this:

```text
clinic-management-system/
├── main.py
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── auth.py
│   ├── dashboard.py
│   ├── registration.py
│   ├── billing.py
│   └── triage.py
├── database/
│   └── clinic.db
└── README.md
```

## License

This project is for educational use. You may modify and expand it for school, portfolio, or prototype purposes.

## Author

Created as a Python Tkinter clinic management system project.
