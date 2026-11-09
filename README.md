# SecureStrokeCare – Secure Stroke Data Management System

A Flask web app for viewing and managing stroke patient records, built for COM7033 Secure Software Development as part of my MSc in Artificial Intelligence and Data Science at Leeds Trinity University.

The brief was to handle sensitive healthcare-style data securely, so most of the work went into the security side: who can log in, what each role can do, how passwords are stored, and a record of who touched which patient. The patient data is a stroke dataset of 5,110 records (249 stroke cases) provided by the course instructor, included in the repo as a CSV and a cleaned JSON file.

## What it does

- **Accounts.** People register and log in with a username and password. Passwords are hashed with bcrypt, and sessions are cookie-based.
- **Two roles.** Regular users (the clinician view) can browse the patient list and open individual records. Admins can also edit age, BMI, hypertension and heart disease values, delete records, see the list of registered users, and read the security logs.
- **Patient list.** Filter by stroke status, gender and smoking status, and sort by age.
- **Audit trail.** Logins (successful and failed), logouts, list views, record views, edits and deletes are written to MongoDB with the actor, a timestamp and any details. Admins can read the latest 200 entries in the app.

## How it's built

Python and Flask, with the app split into blueprints for authentication, patients and admin pages. User accounts and roles live in SQLite. Patient records and logs live in MongoDB, so account data and clinical data sit in separate databases. The interface uses Bootstrap 5 with a blue theme.

```
SecureStrokeCare/
├── app.py               app factory and entry point
├── auth_routes.py       register, login, logout
├── stroke_routes.py     patient list, detail, edit, delete
├── admin_routes.py      dashboard, users, logs
├── db_sqlite.py         users table and default admin
├── db_mongo.py          patient and log queries
├── decorators.py        login_required and admin_required
├── security_logging.py  audit log helpers
├── prepare_dataset.py   cleans the CSV into JSON
├── import_to_mongo.py   loads the JSON into MongoDB
├── templates/  static/  tests/
```

## Running it locally

You'll need Python 3.10 or newer and a MongoDB instance, either local or Atlas.

1. Create and activate a virtual environment, then install the dependencies. The requirements file doesn't list pytest, and pandas is only needed if you want to regenerate the JSON.

   ```
   pip install -r SecureStrokeCare/requirements.txt pytest
   ```

2. Create a `.env` file in the repo root:

   ```
   SECRET_KEY=pick-a-long-random-string
   SQLITE_DB_PATH=stroke_users.db
   MONGO_URI=your-mongodb-connection-string
   MONGO_DB_NAME=stroke_db
   ```

3. Load the patient data once. Running it twice will duplicate the records.

   ```
   python -m SecureStrokeCare.import_to_mongo
   ```

4. Start the app from the repo root and open http://127.0.0.1:5000.

   ```
   python -m SecureStrokeCare.app
   ```

Run everything as a module from the repo root. `python SecureStrokeCare/app.py` fails with a `ModuleNotFoundError`.

On first start the app creates the SQLite tables and a default admin account. The credentials are set in `create_default_admin()` in `db_sqlite.py`, so change that password straight away if you run this anywhere other than your own machine.

## Tests

```
pytest
```

There are five tests covering the home page, registration and login, admin access and the patient list. They log in as the default admin and logins write to the audit log, so MongoDB needs to be running. The registration test also adds a real user to the SQLite database each time it runs.

## Security: what's in place

- bcrypt password hashing with per-password salts, and a minimum length of 8 characters
- Parameterised SQL for every SQLite query
- `login_required` and `admin_required` decorators on the sensitive routes, with deletes accepted only by POST
- New accounts always get the `user` role, so nobody can register themselves as an admin
- The same message for an unknown username and a wrong password
- Jinja2 auto-escaping, with no `|safe` anywhere in the templates
- Secrets read from `.env`, which is git-ignored, and debug mode off

## Known limitations

This is coursework with a public dataset, not something I'd put in front of real patients. The gaps I know about:

- No CSRF tokens on any form, including the admin delete button.
- No rate limiting or lockout on login attempts, and no session cookie hardening (Secure, SameSite).
- Registration is open and every registered user can see every patient record. A real system would need approved accounts and tighter scoping.
- The default admin password and a fallback `SECRET_KEY` are in the code, and there's no way to change a password yet.
- The edit form doesn't validate numbers, so a bad value causes a server error.
- Authorisation reads the `role` column. The separate `admins` table isn't used.

## Files

- `SecureStrokeCare/`: the application, tests, dataset and `CHECKLIST.md`
- `SecureStrokeCare – Secure Stroke Data Management System.pptx`: a 14-slide presentation of the project

## Please don't copy

This is my own assessed work, shared for my portfolio. Don't submit it as yours. If it helps your thinking, cite it.

## Contact

- GitHub: [Zarin2000](https://github.com/Zarin2000)
- LinkedIn: [Zarin Tasnim Nuzhat](https://www.linkedin.com/in/zarin-tasnim-nuzhat-829007202)
- ORCID: [0009-0006-3469-1876](https://orcid.org/0009-0006-3469-1876)
