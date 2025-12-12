# SecureStrokeCare – Secure Stroke Data Management System
SecureStrokeCare is a web-based application developed for the COM7033 Secure Software Development module. 
The aim of the project is to build a secure, practical, and user-friendly system that allows authorised users to view, manage, and update stroke patient information while ensuring that all interactions are properly authenticated, controlled, and audited.

The system is intentionally designed around common industry patterns for secure healthcare applications. 
It separates user management from clinical data, enforces security controls consistently, and presents 
information through a modern and accessible interface based on an Elegant Blue healthcare theme.

## 1. Project Purpose

Stroke patient records contain sensitive data, so this project demonstrates how to handle such information 
safely in a web environment. SecureStrokeCare incorporates:

- Authentication and encrypted password storage  
- Role-based access control (RBAC)  
- Separation between user accounts and clinical data  
- Security event logging and audit trails  
- A responsive interface suitable for clinical environments  

In short, the application shows how secure software engineering principles can be applied to a realistic 
healthcare-style scenario.

## 2. Main Features

### Authentication and Account Management
- User registration and login
- Password hashing using `bcrypt` with salts
- Session-based authentication
- Login success/failure logging

### Role-Based Access Control
- Regular users can view patient lists and details
- Administrators can additionally:
  - Edit patient records
  - Delete records
  - View the registered user list
  - View detailed security logs

### Patient Data Handling
- Patient information stored in MongoDB (`stroke_records`)
- Filtering by stroke status, gender, smoking status, and age sorting
- Individual patient detail pages
- Admin-only editing features

### Security Logging
All critical actions are recorded:
- Login attempts
- Logouts
- Viewing patient lists or specific patient records
- Editing or deleting patient data

Logs are stored in MongoDB and are visible to administrators through a dedicated dashboard.

### Modern User Interface
- Built with Bootstrap 5
- Elegant Blue healthcare design
- Subtle icon animations
- Medical cross texture on featured cards
- Fully responsive for desktop, tablet, and mobile

## 3. Technology Stack

- **Python / Flask**
- **SQLite** for user accounts and roles
- **MongoDB** for patient data and audit logs
- **bcrypt** for secure password hashing
- **Bootstrap 5** + custom CSS and JS
- **pytest** for automated testing
- **python-dotenv** for configuration

## 4. System Architecture

SecureStrokeCare follows a modular structure based on Flask blueprints.

### Component Overview

- `auth_routes.py` – registration, login, logout
- `stroke_routes.py` – viewing and managing patient data
- `admin_routes.py` – admin dashboard, user list, security logs
- `db_sqlite.py` – user database management and default admin creation
- `db_mongo.py` – patient and logging database operations
- `decorators.py` – RBAC enforcement
- `security_logging.py` – structured event logging
- `/templates` – user interface
- `/static` – CSS, JS

### Architecture diagram (ASCII)

```text
+------------------+        HTTP        +-----------------------+
|     Browser      | <----------------> |        Flask          |
| (clinician/admin)|                    |  (app.py, blueprints) |
+------------------+                    +-----------+-----------+
                                                   |
                                                   |
                             +---------------------+----------------------+
                             |                                            |
                  +----------v-----------+                     +----------v-----------+
                  |  Authentication      |                     |   Stroke Patients    |
                  |  auth_routes.py      |                     |   stroke_routes.py   |
                  +----------+-----------+                     +----------+-----------+
                             |                                            |
                  +----------v-----------+                     +----------v-----------+
                  |      db_sqlite.py    |                     |      db_mongo.py     |
                  |  users, roles, admin |                     | stroke_records, logs |
                  +----------+-----------+                     +----------+-----------+
                             |                                            |
                      +------v------+                              +------v------+
                      |  SQLite DB  |                              |  MongoDB    |
                      +-------------+                              +-------------+

## 5. Security Principles and Controls

SecureStrokeCare implements several layers of security designed to protect both user accounts 
and sensitive clinical information.

### Password Security
- All passwords are hashed using bcrypt with automatically generated salts.
- Plaintext passwords are never stored or logged.
- Hashes are stored securely in SQLite.

### Access Control
- Login is required for all patient-related pages.
- Administrator-only features are protected using an `admin_required` decorator.
- Only authenticated sessions can perform sensitive operations.

### Database Security
- SQLite queries use parameterised statements to prevent SQL injection.
- MongoDB interactions use structured dictionary filters, which eliminate dynamic query risks.
- User accounts and clinical data are separated into different databases by design.

### Logging and Auditing
All critical operations are logged, including:
- Login attempts (success and failure)
- Logout events
- Viewing of patient lists and individual records
- Editing and deleting patient data

Each log entry includes an action, actor, timestamp, and optional details.

### Configuration Security
Sensitive settings are stored in a `.env` file:
- SECRET_KEY=......
- SQLITE_DB_PATH=stroke_users.db
- MONGO_URI=.......
- MONGO_DB_NAME=stroke_db
This file is excluded from Git to prevent exposure of secrets.

## 6. Installation Guide

### Step 1: Installing Dependencies
From the project root:
pip install -r SecureStrokeCare/requirements.txt

### Step 2: Creating a .env File
I mentioned before in the point 5.

### Step 3: Running the Application
- python SecureStrokeCare/app.py
- Visiting: http://127.0.0.1:5000
- Default Admin Login:
 username: admin
 password: AdminPass123!
 
## 7. Testing

Tests are located in: SecureStrokeCare/tests/
Run all tests:pytest
The suite checks:
[a] Home page availability.
[b]Registration and login functionality
[c]Admin dashboard access
[d]Patient list accessibility
 
## 8. Project Structure

The project follows a modular structure using Flask blueprints to separate authentication,
patient management, and admin functionalities.

SecureStrokeCare/
├── app.py
├── auth_routes.py
├── stroke_routes.py
├── admin_routes.py
├── db_sqlite.py
├── db_mongo.py
├── decorators.py
├── security_logging.py
├── utils.py
├── requirements.txt
├── README.md
├── CHECKLIST.md
├── __init__.py
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── profile.html
│   ├── stroke_list.html
│   ├── stroke_detail.html
│   ├── stroke_edit.html
│   ├── admin_dashboard.html
│   ├── admin_users.html
│   └── admin_logs.html
│
├── static/
│   ├── css/styles.css
│   └── js/app.js
│
└── tests/
    ├── test_auth.py
    ├── test_admin.py
    └── test_stroke.py
 
## 9. Potential Future Works 

A number of improvements could be introduced in future works:
1)Password reset or multi-factor authentication (MFA)
- Increases account security and usability.

2)Pagination and search
- Useful for larger clinical datasets.

3)More granular roles
- Such as clinician, auditor, or researcher.

4)REST API with JWT
- Allows integration with analytics tools or external healthcare systems.

5)Containerisation with Docker
Makes deployment more consistent and repeatable.

6)Automated dataset importers
- For bulk patient record updates.
 
## 10. Acknowledgements

This application was developed as part of the COM7033 Secure Software Development module in the course "MS in Data Science and Artificial Intelligence" at Leeds Trinity University. It incorporates concepts and techniques drawn from:

a) Flask documentation
b) OWASP Top 10 security guidelines
c) MongoDB security recommendations
d) Python bcrypt documentation
 



