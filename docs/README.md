# Urban Spark: Restaurant Franchise Reservation & Management System

**Course:** EXSM 3951 Python Project  
**Team:** Ashray Sikka, Ajay Paterson, Michael Hubel  
**Deadline:** May 25, 2026

---

## What Is This Project?

Urban Spark is a web application for a restaurant franchise. It lets customers browse the menu, make reservations, and place orders online. It also gives staff members: managers, servers, kitchen staff, delivery drivers, and owner, their own dashboards to manage day-to-day operations.

---

## What You Need Before You Start

You need to install a few things on your computer before the app will run. Don't worry if you haven't done this before, just follow each step in order.

### 1. Install Python

Python is the programming language this app is built with.

- Go to https://www.python.org/downloads/
- Download Python **3.12 or higher**
- Run the installer
- **Important:** During installation, check the box that says **"Add Python to PATH"** before clicking Install

To confirm Python installed correctly, open your Terminal (Mac) or Command Prompt (Windows) and type:
`python --version`
You should see something like `Python 3.12.x`

---

### 2. Install Git

Git is the tool that lets you download the project from GitHub.

- Go to https://git-scm.com/downloads
- Download and install for your operating system
- Leave all settings as default during installation

To confirm Git installed correctly, type:
`git --version`

---

## How to Set Up the Project

Follow these steps exactly, in order.

### Step 1: Download the project

Open your Terminal or Command Prompt and run:

```bash
git clone https://github.com/Web-Development-UAlberta/exsm-3943-3951-sp1-c-python-project-restaurant-scenario-python-project.git
```

This downloads the project to your computer. Then move into the project folder:

```bash
cd exsm-3943-3951-sp1-c-python-project-restaurant-scenario-python-project
```

---

### Step 2: Create and activate a virtual environment

A virtual environment keeps the project's packages isolated from your system Python so nothing conflicts with other projects on your machine.

**Mac / Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` appear at the start of your terminal line. This means the virtual environment is active. Run all following commands with it active.

To deactivate it later when you are done working on the project:
```bash
deactivate
```

---

### Step 3: Install project dependencies

The project uses several Python packages. Install them all at once by running:

```bash
pip install -r requirements.txt
```

This reads the `requirements.txt` file and installs everything the project needs — Django, pytest, Pillow, and more. It may take a minute.

---

### Step 4: Move into the Django project folder

```bash
cd Python_Project
```

All the following commands need to be run from inside this folder.

---

### Step 5: Set up the database

This creates the database file and all the tables the app needs. Run:

```bash
python manage.py migrate
```

You should see a list of migrations being applied. This is normal.

---

### Step 6: Seed the database with test data

This populates the app with sample users, menu items, tables, orders, and reservations so everything is ready to use immediately.

```bash
python seed.py
```

You should see a summary printed in the terminal confirming all records were created. See the **Test Logins** section below for credentials.

---

### Step 7: Create an admin account

This creates a superuser account so you can log into the Django admin panel and add staff invite records.

```bash
python manage.py createsuperuser
```

You will be asked to enter a username, email, and password. Remember these as you will need them to log in.

---

### Step 8: Start the app

```bash
python manage.py runserver
```

You should see:
`Starting development server at http://127.0.0.1:8000/`

Open your browser and go to **http://127.0.0.1:8000/** and the app will be running.

To stop the server press `Ctrl + C` in your terminal.

---

## Test Logins

All test accounts use the password `TestPass123!`

| Username | Role | Notes |
|---|---|---|
| owner1 | Owner | Diana Prince — full access across all locations |
| manager1 | Manager | Bruce Wayne — manages Urban Spark Downtown |
| server1 | Server/Host | Peter Parker — assigned to tables T1 and T2 |
| server2 | Server/Host | Natasha Romanoff — assigned to table T3 |
| kitchen1 | Kitchen Staff | Tony Stark |
| driver1 | Delivery Driver | Steve Rogers — has an active delivery |
| driver2 | Delivery Driver | Sam Wilson — no active deliveries |
| customer1 | Customer | Clark Kent — 1500 loyalty points |
| customer2 | Customer | Lois Lane — 500 loyalty points |
| customer3 | Customer | Barry Allen — 2500 loyalty points |

---

## How to Run the Tests

To run all tests and see if everything is working correctly:

```bash
pytest
```

You should see all tests passing with a green summary at the end. If anything is red, something needs to be fixed before merging.

To run a specific test file:

```bash
pytest restaurant/tests/test_models.py
pytest restaurant/tests/test_forms.py
pytest restaurant/tests/test_views.py
pytest restaurant/tests/test_staff.py
```

---

## How to Log In as Staff

Staff accounts cannot be created through the normal signup page. A manager or owner must first add the staff member's email address through the admin panel.

**Step 1**: Log into the Django admin panel at:
`http://127.0.0.1:8000/admin/`
Use the superuser account you created in Step 7.

**Step 2**: Find **Staff Invites** and click **Add Staff Invite**

**Step 3**: Enter the staff member's email address and select their role, then save

**Step 4**: The staff member can now go to:
`http://127.0.0.1:8000/restaurant/staff_signup/`
And sign up using the email address that was added

---

## User Roles

| Role | What They Can Do |
|---|---|
| Customer | Browse menu, make reservations, place orders, manage their profile |
| Manager | Full access to their location's inventory, orders, reservations, menu, staff |
| Server/Host | View floor plan, update table status, place orders on behalf of customers |
| Kitchen Staff | View and update order statuses on the kitchen dashboard |
| Delivery Driver | View their assigned delivery orders |
| Owner | Full access across all locations |

---

## Project Structure