# 🎓 Result Analysis System

A web-based **Flask + MySQL** mini project to manage and analyze student academic results.  
This system allows you to **add**, **edit**, **delete**, and **view** results with automatic **percentage and grade** calculation.

---

## 🚀 Features
- Add new student result entries  
- Edit or delete existing results  
- View result analysis by student roll number  
- Calculate total marks, percentage, and grade automatically  
- Flash messages for user actions  
- Responsive HTML + CSS + JS front-end  

---

## 🛠️ Tech Stack
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python (Flask)  
- **Database:** MySQL (using `mysql-connector-python`)  
- **Environment:** Virtualenv (venv)

---

## 📂 Project Structure
Result_Analysis_System/
│
├── app.py
├── models.py
├── config.py
├── requirements.txt
│
├── static/
│ ├── css/
│ │ └── style.css
│ └── js/
│ └── main.js
│
└── templates/
├── base.html
├── index.html
├── add_result.html
├── edit_result.html
└── view_result.html


1] Create a virtual environment
  python -m venv venv
  venv\Scripts\activate

2] Install dependencies
  pip install -r requirements.txt

3]Update database config
    DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',
    'database': 'result_db'
   }

5] Run the app
 python app.py

