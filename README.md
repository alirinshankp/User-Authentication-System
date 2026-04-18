# 🔐 User Authentication System — Flask

A **Full Stack Web Application** with complete user authentication built using **Python (Flask)**, **HTML**, **CSS**, **SQLite**, and **Werkzeug** security — as part of the Python Full Stack Web Development Internship — Task 2 at [Maincrafts Technology](http://www.maincrafts.com).

This project extends Task 1 by adding secure **Register**, **Login**, **Session Management**, and **Logout** functionality.

---

## 📌 About the Project

A secure authentication system where:
- 👤 Users can **register** a new account
- 🔐 Users can **login** with hashed password verification
- 🏠 Logged-in users access a **protected dashboard**
- 🚪 Users can **logout** safely, clearing their session
- ❌ Unauthenticated users are **redirected** to login

---

## ✨ Features

| Feature | Description |
|---|---|
| User Registration | Create account with username & password |
| Password Hashing | Passwords stored securely using Werkzeug |
| User Login | Verified against hashed password in DB |
| Session Management | Flask built-in session tracks logged-in user |
| Protected Dashboard | Only accessible when logged in |
| Logout | Clears session securely |
| Error Handling | Shows friendly error messages |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Frontend | HTML, CSS |
| Database | SQLite (built-in) |
| Security | Werkzeug Password Hashing |
| Sessions | Flask built-in session |

---

## 📁 Project Structure

```
python-fullstack-task2/
├── app.py                  # Flask backend (auth logic)
├── database.db             # SQLite DB (auto-created on first run)
├── templates/
│   ├── register.html       # Registration page
│   ├── login.html          # Login page
│   └── dashboard.html      # Protected dashboard
├── static/
│   └── style.css           # CSS styling for all pages
└── README.md
```

---

## ⚙️ How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/your-username/python-fullstack-task2.git
cd python-fullstack-task2
```

### 2. Install dependencies
```bash
pip install flask werkzeug
```

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
```
http://127.0.0.1:5000/register
```

> ✅ `database.db` is auto-created on first run. No manual setup needed!

---

## 🔄 Authentication Flow

```
User visits /register
    → Fills username + password
    → Password is HASHED using Werkzeug
    → Stored in SQLite database
    → Redirected to /login

User visits /login
    → Enters credentials
    → Password verified against hash
    → Session['user'] is set
    → Redirected to /dashboard

User visits /dashboard
    → Session checked
    → If logged in → show dashboard
    → If NOT logged in → redirect to /login

User clicks Logout
    → Session cleared
    → Redirected to /login
```

---

## 🛡️ Security Concepts Used

- **Password Hashing** — passwords are never stored as plain text
- **Session-based Authentication** — Flask session tracks login state
- **Protected Routes** — dashboard checks session before rendering
- **Secure Logout** — session.pop() completely removes user session
- **Duplicate Username Check** — SQLite UNIQUE constraint prevents duplicates

---

## 📚 What I Learned

- How to implement a full authentication system in Flask
- Werkzeug password hashing and verification
- Flask session management
- Protecting routes from unauthorized access
- Handling login errors and duplicate registrations

---

## 🙌 Acknowledgements

- Internship Task by **Maincrafts Technology**
- [Flask Documentation](https://flask.palletsprojects.com)
- [Werkzeug Security Docs](https://werkzeug.palletsprojects.com)
- [OWASP Password Guidelines](https://owasp.org/www-project-top-ten/)
# User-Authentication-System
# User-Authentication-System
