# Finance Expense Tracker (Flask + MySQL + JWT)

## Project Overview

The **Finance Expense Tracker** is a full-stack web application that allows users to manage their income and expenses securely.
It includes **user authentication using JWT**, **role-based access control**, and **financial summaries**.

This project was built as part of an internship assignment to demonstrate backend API development, authentication, database integration, and frontend interaction.

---

## Features

### User Management

- User Registration
- User Login (JWT Authentication)
- Active/Inactive User Status
- Role-Based Access Control

### Authentication

- Secure Login using JWT Tokens
- Protected API Routes
- Session handling using tokens

### Expense Management

- Add Income and Expense Records
- Edit Records
- Delete Records
- View All Records

### Role-Based Access

- **Admin**
  - Add Records
  - Edit Records
  - Delete Records

- **Viewer**
  - View Records Only
  - Cannot Modify Data

### Financial Reports

- Total Income
- Total Expense
- Balance Calculation
- Category Summary
- Monthly Summary

---

## Tech Stack

### Backend

- Python
- Flask
- Flask-JWT-Extended
- SQLAlchemy
- MySQL

### Frontend

- HTML
- JavaScript (Fetch API)

### Database

- MySQL

---

## Project Structure

finance-expense-tracker/

│ ├── app.py
│ ├── routes.py
│ ├── models.py
│ ├── extensions.py
│ ├── config.py
│ ├── requirements.txt

├── finance_frontend/
│ ├── login.html
│ ├── dashboard.html

├── database.sql
├── README.md
├── .gitignore

---

## Installation & Setup

Follow these steps to run the project locally.

---

### Step 1 — Clone Repository

```bash
git clone https://github.com/vidhijain0211/finance-expense-tracker.git

cd finance-expense-tracker
```

Replace:

```text
vidhijain0211
```

with your GitHub username.

---

### Step 2 — Install Dependencies

Go inside backend folder:

```bash
cd finance_backend

pip install -r requirements.txt
```

---

### Step 3 — Setup MySQL Database

Open MySQL and run:

```sql
CREATE DATABASE finance_db;

USE finance_db;

CREATE TABLE user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    role VARCHAR(50),
    status VARCHAR(50) DEFAULT 'active'
);

CREATE TABLE record (
    id INT PRIMARY KEY AUTO_INCREMENT,
    amount FLOAT,
    category VARCHAR(100),
    description VARCHAR(255),
    type VARCHAR(50),
    date DATE,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES user(id)
);
```

---

### Step 4 — Configure Database

Open:

```text
config.py
```

Update:

```python
DB_USERNAME = "root"
DB_PASSWORD = "1234"
DB_HOST = "localhost"
DB_NAME = "finance_db"
```

Change password if needed.

---

### Step 5 — Run Backend Server

````

Run:

```bash
python app.py
````

Server will start at:

```text
http://127.0.0.1:5000
```

---

### Step 6 — Open Frontend

Open:

```text
frontend/login.html
```

in browser.

---

## API Endpoints

### User APIs

| Method | Endpoint  | Description       |
| ------ | --------- | ----------------- |
| POST   | /register | Register new user |
| POST   | /login    | Login user        |
| GET    | /profile  | Get user profile  |

---

### Record APIs

| Method | Endpoint      | Description   |
| ------ | ------------- | ------------- |
| POST   | /records      | Add record    |
| GET    | /records      | Get records   |
| PUT    | /records/{id} | Update record |
| DELETE | /records/{id} | Delete record |

---

### Summary APIs

| Method | Endpoint          | Description           |
| ------ | ----------------- | --------------------- |
| GET    | /summary          | Get financial summary |
| GET    | /category-summary | Category-wise summary |
| GET    | /monthly-summary  | Monthly summary       |

---

## Example Roles

### Admin User

Can:

- Add records
- Edit records
- Delete records
- View records

---

### Viewer User

Can:

- View records only
- Cannot modify data

---

## Security Features

- JWT Authentication
- Protected Routes
- Role-Based Authorization
- Password Hashing

## Future Improvements

- UI Styling using CSS
- Charts using Chart.js
- Export Reports
- User Profile Page
- Password Reset Feature

---

## Author

**Vidhi Jain**

---

## License

This project is created for educational and internship assignment purposes.
