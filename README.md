# 🏋️ Gym Membership Management System

A Python-based **Gym Membership Management System** that helps manage gym operations efficiently using a **MySQL database**. This menu-driven application allows users to manage members, trainers, training sessions, and membership records through a simple command-line interface.

---

## 📌 Features

### 👤 Member Management
- Add new members
- View all members
- Search members by name
- Update member details
- Delete member records

### 💪 Trainer Management
- Add trainers
- View all trainers
- Search trainers by name
- Update trainer details
- Delete trainer records

### 🏃 Session Management
- Schedule training sessions
- View all sessions
- Search sessions by date
- Update session details
- Delete sessions

### 📅 Membership Tracking
- Track membership expiration dates
- Manage membership start and end dates

---

## 🛠️ Technologies Used

- Python 3
- MySQL
- MySQL Connector for Python (`mysql-connector-python`)
- SQL
- Visual Studio Code

---

## 📂 Project Structure

```text
Gym-Management-System/
│
├── gym_membership_management.py
├── README.md
└── database.sql
```

---

## ⚙️ Prerequisites

Before running the project, install:

- Python 3.x
- MySQL Server
- MySQL Workbench (Recommended)

Install the required Python package:

```bash
pip install mysql-connector-python
```

---

## 🚀 Setup

### 1. Clone the repository

```bash
git clone https://github.com/Kr1shika12/Gym-Management-System.git
```

### 2. Open the project folder

```bash
cd Gym-Management-System
```

### 3. Create the database

Open MySQL Workbench and execute the `database.sql` file.

### 4. Update database credentials

Open `gym_membership_management.py` and update the MySQL connection details if required:

```python
host = "localhost"
user = "root"
password = "YOUR_PASSWORD"
database = "gym_membership_management"
```

### 5. Run the project

```bash
python gym_membership_management.py
```

or

```bash
py gym_membership_management.py
```

---

## 📋 Menu Options

- Add Member
- Add Trainer
- Add Session
- Update Member
- Update Trainer
- Update Session
- Delete Member
- Delete Trainer
- Delete Session
- View All Members
- Search Member by Name
- View All Trainers
- Search Trainer by Name
- View All Sessions
- Search Session by Date
- Track Membership Expiration
- Exit

---

## 📚 Concepts Used

- Python Programming
- Functions
- MySQL Database Connectivity
- CRUD Operations
- SQL Queries
- Menu-Driven Programming
- Database Management

---

## 🚀 Future Enhancements

- User Authentication
- Attendance Management
- Payment & Billing System
- GUI using Tkinter or PyQt
- Email Notifications
- Reports and Analytics
- Export Data to Excel/PDF

---

## 👩‍💻 Author

**Krishika**

GitHub: https://github.com/Kr1shika12

---

## 📄 License

This project was developed for educational and learning purposes.
