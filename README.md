🔐 API Security 
📌 Project Overview

This project demonstrates the difference between a secured and unsecured API using a simple Flask application.
It simulates how malicious inputs can affect an API when input validation is not applied.

The application detects common attack patterns such as:

SQL Injection

Script Injection (XSS)

Path Traversal

Suspicious keywords like admin, root, etc.

🚀 Features

🔓 Unsecured Mode (No validation – Vulnerable API)

🔒 Secured Mode (Input validation applied)

🚨 Detects malicious patterns

🌐 Web-based interface

📊 JSON response output

🛠️ Technologies Used

Python

Flask

HTML

JavaScript (for frontend interaction)

📂 Project Structure
API_SECURITY/
│── server.py
│── templates/
│   └── index.html
│── static/
⚙️ How to Run the Project
1️⃣ Install Dependencies
pip install flask
2️⃣ Run the Server
python server.py
3️⃣ Open in Browser
http://localhost:8000
🧪 Example Attack Inputs
' OR 1=1 --
<script>alert('hack')</script>
../etc/passwd
admin
🎯 Learning Outcome

Understand API vulnerabilities

Learn importance of input validation

Simulate attack detection logic

Basic Flask API development

📌 Future Improvements

Database integration

JWT Authentication

Rate Limiting

Logging system

Deployment on cloud

Agar chaho to main tumhare project ke liye professional GitHub style README with badges + screenshots + demo section bhi bana deta hoon 🔥
Batao normal chahiye ya professional level?

give me for copy past

Bilkul Dipanshu 👍
Yeh ready-to-copy README.md content hai — direct GitHub me paste kar do 👇

🔐 API Security Simulation (Flask)
📌 Project Overview

This project demonstrates the difference between a Secured API and an Unsecured API using a simple Flask application.

It simulates how malicious user inputs can exploit an API when proper input validation is not applied. The system checks for common attack patterns and classifies inputs as SAFE or UNSAFE.

🚀 Features

🔓 Unsecured Mode (No validation – Vulnerable API)

🔒 Secured Mode (Input validation enabled)

🚨 Detects malicious patterns

🌐 Web-based interface

📊 JSON response output

🧠 Simple attack simulation logic

🛠️ Technologies Used

Python 3

Flask

HTML

CSS

JavaScript

📂 Project Structure
API_SECURITY/
│── server.py
│── templates/
│   └── index.html
│── static/
⚙️ How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/yourusername/API_SECURITY.git
cd API_SECURITY
2️⃣ Install Dependencies
pip install flask
3️⃣ Run the Server
python server.py
4️⃣ Open in Browser
http://localhost:8000
🧪 Example Attack Inputs

Try these inputs in secured mode:

' OR 1=1 --
<script>alert('hack')</script>
../etc/passwd
admin
root
🔎 How It Works

In Unsecured Mode, no validation is applied, and all inputs are treated as vulnerable.

In Secured Mode, the system checks user input against predefined attack keywords.

If malicious patterns are detected → Marked as UNSAFE

Otherwise → Marked as SAFE

🎯 Learning Outcomes

Understand common API vulnerabilities

Learn importance of input validation

Simulate attack detection logic

Build a basic Flask-based API system

📌 Future Improvements

Add Database Integration

Implement JWT Authentication

Add Rate Limiting

Add Logging System

Deploy on Cloud (Render / Railway / AWS)

👨‍💻 Author

Dipanshu Mathankar
