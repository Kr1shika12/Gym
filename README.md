# 🏋️ Gym Membership Management System

A Python-based Gym Membership Management System that helps manage gym operations efficiently using a MySQL database. The application provides a menu-driven interface to manage members, trainers, training sessions, and membership records.

## 📌 Features

### 👤 Member Management
- Add new members
- Update member details
- Delete members
- View all members
- Search members by name

### 💪 Trainer Management
- Add trainers
- Update trainer information
- Delete trainers
- View all trainers
- Search trainers by name

### 🏃 Session Management
- Schedule training sessions
- Update session details
- Delete sessions
- View all sessions
- Search sessions by date

### 📅 Membership Tracking
- Track expired memberships
- View membership start and end dates

---

## 🛠️ Technologies Used

- Python 3
- MySQL
- mysql-connector-python
- SQL
- VS Code

---

## 📂 Database Tables

The project uses three tables:

- **Members**
- **Trainers**
- **Sessions**

These tables are linked using foreign keys to maintain data consistency.

---

## 📋 Project Structure

```
Gym-Membership-Management-System/
│
├── gym_membership_management.py
├── README.md
└── database.sql
```

---

## ⚙️ Prerequisites

- Python 3.x
- MySQL Server
- MySQL Workbench (optional)
- mysql-connector-python

Install the required package:

```bash
pip install mysql-connector-python
```

---

## 🗄️ Database Configuration

Create a MySQL database:

```sql
CREATE DATABASE gym_membership_management;
```

Update the database connection credentials inside the project if needed:

```python
host="localhost"
user="root"
password="your_password"
database="gym_membership_management"
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/Kr1shika12/Gym-Management-System.git
```

Navigate to the project folder:

```bash
cd Gym-Management-System
```

Run the program:

```bash
python gym_management.py
```

---

## 📖 Menu Options

```
1. Add Member
2. Add Trainer
3. Add Session
4. Update Member
5. Update Trainer
6. Update Session
7. Delete Member
8. Delete Trainer
9. Delete Session
10. Show All Members
11. Search Member by Name
12. Show All Trainers
13. Search Trainer by Name
14. Show All Sessions
15. Search Session by Date
16. Track Membership Expiration
0. Exit
```

---

## ✨ Key Concepts Used

- Python Functions
- Modular Programming
- MySQL Database Connectivity
- CRUD Operations
- SQL Queries
- Foreign Keys
- Menu-Driven Programming
- Exception Handling (can be extended)

---

## 🚀 Future Enhancements

- User Login Authentication
- GUI using Tkinter or PyQt
- Billing and Payment Management
- Attendance Tracking
- BMI Calculator
- Email Notifications for Membership Expiry
- Dashboard and Reports
- Export Records to Excel/PDF

---

## 👩‍💻 Author

**Krishika**

GitHub: https://github.com/Kr1shika12

---

## 📜 License

This project is developed for educational and learning purposes.
