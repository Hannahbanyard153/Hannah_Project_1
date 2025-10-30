# 🧑‍💻 About Me – Hannah Banyard

## 👋 Hi there!

Hey! I'm **Hannah**, currently completing the **Code First Girls Degree Programme (Autumn 2025)**.  
I currently work as a **Neonatal Nurse 🧸**, so I’m a **career switcher** — bringing strong problem-solving, empathy, and attention to detail from healthcare into tech.

---

## 🌟 Interests

- 💻 Technology & innovation  
- 🚴‍♀️ Cycling and wellbeing  
- 🌿 Nature and wildlife  
- 🎨 Crafts and art  
- 📚 Reading  
- 🐈 Cats  

---

## 💡 3 Reasons I Love Technology

1. I’ve grown up watching technology evolve — it’s amazing how much has changed in one lifetime 🌍  
2. It allows me to be creative in a logical way 🎨  
3. There are endless opportunities for learning and growth 💡  

---

## 🧠 Programming Experience

- Completed **Python**, **SQL**, and **JavaScript** kick-starter courses  
- Continued learning through **YouTube**, **Codecademy**, and **CFG projects**  
- Built projects involving:
  - Using GitHub for version control, managing projects, tracking changes, and sharing my work with others.
  - Consuming and creating **APIs**
  - Working with **JSON data**
  - Designing and interacting with **MySQL databases**
  - Creating full **CRUD apps** with **Flask** and **Python**

---

## 🔗 Connect on LinkedIn
👉 [LinkedIn Profile](#) *(https://www.linkedin.com/in/hannah-banyard-7479a9364/)*

---

# 🐾 Pet Adoption Portal

A **Python + MySQL project** that manages pets available for adoption at a fictional pet adoption center.  
It includes a **Flask API backend** and a **command-line interface (CLI)** frontend.

---

## 🚀 Features

- View all pets in the system  
- View only available or adopted pets  
- Add new pets to the database  
- Delete pets by ID  
- Interacts with a **Flask REST API** and **MySQL database**

---

## 🧰 Tech Stack

| Area | Technologies Used |
|------|--------------------|
| **Backend** | Python (Flask) |
| **Database** | MySQL |
| **Frontend / CLI** | Python (Requests, Tabulate) |
| **API Communication** | JSON, HTTP (GET / POST / DELETE) |
| **Tools** | PyCharm / VSCode, GitHub |

---

## 🗂️ File Overview

| File | Description |
|------|--------------|
| `pet_adoption_api.py` | Main Flask API (server) |
| `User_Interface.py` | Command-line interface for users |
| `db_utils.py` | Handles database connections & queries |
| `Config.py` | Stores MySQL login credentials |
| `pet_adoption_db.sql` | SQL schema for the database |
| `requirements.txt`  | |

---

## ⚙️ Setup Instructions

## 🛠️ What You Need Before Starting

### Make sure you have **Python 3.8 or later** installed on your computer.  
To check, open a terminal (or Command Prompt) and type:

Windows:
```bash
pip python version
```
Mac/Linux:
```bash
pip3 python version
```

### Make sure you have **MySQL** installed on your computer:
```bash
mysql --version
```
### Make sure required libraries are installed:

Before running the project, ensure all necessary Python libraries are installed on your system.

If you’re using an IDE such as VS Code or PyCharm, missing libraries are usually highlighted automatically.
You can hover over the import (e.g., import flask) and click “Install package” — your editor will handle the installation for you.

Alternatively, you can install the required libraries manually from the terminal.

Open a terminal window and enter the following commands **one at a time**:

Windows:
```bash
pip install flask
pip install flask-cors
pip install requests
```
Mac/ Linux:
```bash
pip3 install flask
pip3 install flask-cors
pip3 install requests
```

## Edit Config.py with your own MySQL details:
    USER = "your_mysql_username" 
    PASSWORD = "your_mysql_password" 
    HOST = "localhost" 
    DATABASE = "pet_adoption_db" 

## Run the SQL script in MySQL to create the database: 
source pet_adoption_db.sql 

## ▶️ Running the Project:
Step 1 — Start the Flask API python pet_adoption_api.py 
You’ll see a message like: Running on http://127.0.0.1:5000 

Step 2 — Start the Client (CLI) 

Open a new terminal window: python User_Interface.py

User Menu When running, you’ll see: 

🐾 Welcome to the Pet Adoption Portal 🐾 

1) See all pets in the system
2) See available pets for adoption
3) See adopted pets
4) Add a new pet to the system
5) Delete a pet record 
6) Exit 

The user simply enters a number (1–6) to choose an option.

### Example Interaction: 

Option 1: Displays all pets in a clean table view 

Option 4: Prompts for pet details, adds them to the database 

Option 5: Deletes a pet by ID, with input validation 

### Future Development Ideas: 
- Add user login & authentication 
- Create a simple web front-end with Streamlit or Flask templates 
- Add photo upload support Implement pet search & filters 


### Acknowledgements 
This project was inspired by coursework from the CFG Degree and extended for my personal portfolio.

### License 
This project is open-sourced under the MIT License.