# Mobile Recharge Customer Record System

Student: SAJITH P S | Register number: CCE25CSBS050

A local Django/SQLite application for maintaining mobile recharge customer records. It does not process real recharges or payments. All four required fields are CharFields. Mobile numbers are stored as text to preserve leading zeroes and international prefixes. Operators and plans are free-text fields. Deletion requires a confirmation POST for safety.

## Run in VS Code

1. Extract the ZIP and open the folder containing `manage.py` using File > Open Folder.
2. Install Python 3.10+ and the Microsoft Python and Python Debugger extensions.
3. Open Terminal > New Terminal and run the commands for your OS.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py makemigrations
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Visit http://127.0.0.1:8000/. To debug with F5, select the .venv interpreter via Python: Select Interpreter, then choose Django: Recharge Desk. Stop any previously running server first.

## Task 1: Original Django welcome page

The final homepage replaces the original welcome screen. To demonstrate the original Django welcome page, stop the current server and run `python manage.py runserver --settings=rechargeproject.welcome_settings` using the virtual environment Python. On Windows substitute `.\.venv\Scripts\python.exe` for `python` if not activated. Open the same URL. Stop that server and run the normal command again to restore the completed app.

## Task checklist

| Task | Marks | Implementation |
|---|---:|---|
| 1 | 5 | rechargeproject, customers, installed app, separate welcome settings |
| 2 | 15 | home.html, CSS, JavaScript empty field validation, organisation footer |
| 3 | 6 | Customer model, initial migration |
| 4 | 7 | Add Customer form, save and redirect |
| 5 | 6 | Customer list with serial number and edit/delete links |
| 6 | 6 | Prefilled edit form, update and redirect |
| 7 | 5 | Delete confirmation, POST deletion and redirect |

## Test

Run `python manage.py test` and `python manage.py check` using the virtual environment interpreter. Manually add a fictional record, check the list, edit the plan, and delete it. Try submitting a blank field to verify the JavaScript validation. No real customer data is included.

## GitHub submission

Install Git and GitHub CLI. From the project folder:

```bash
gh auth login
gh auth setup-git
git init
git add .
git commit -m "Mobile Recharge Customer Record System"
git branch -M main
gh repo create Mobile-Recharge-Customer-Record-System --public --source=. --remote=origin --push
gh repo view --web
```

If the repository already exists, instead of `gh repo create`, use `git remote add origin YOUR_REPOSITORY_URL` (or `git remote set-url origin YOUR_REPOSITORY_URL` if origin exists), then `git push -u origin main`. Use a private repository if required by your institution. Do not upload real customer records, credentials, or your SQLite database. Submit the repository URL. The original paper states a deadline of 1 August 2026; check with the instructor about late submission.

This project is for local training, not production deployment. Set production security and access controls before exposing customer data to any network.
