# 🏦 Online Banking System

A professional desktop banking application built using Python, PyQt6, and SQLite, designed with clean architecture, strong OOP principles, and a modern user interface.

This project demonstrates how real-world banking systems separate business logic, data management, and user interface to build scalable and maintainable software.

---

## **📌 Project Overview**
The Online Banking System allows users to securely manage bank accounts through a desktop application. It supports core banking operations such as **Authentication**, **Balance Tracking**, **Deposits**, **Withdrawals**, and **Fund Transfers** — all backed by a structured SQLite database.

The application follows a modular **MVC-inspired architecture**, ensuring clean separation of concerns and long-term scalability.

---

## **🎯 Objectives**
*   ✅ Apply **Object-Oriented Programming (OOP)** concepts in a real-world system.
*   ✅ Build a **modern desktop UI** using PyQt6.
*   ✅ Ensure **data security** and validation.
*   ✅ Design code that is **clean, testable, and maintainable**.
*   ✅ Simulate an **industry-standard banking workflow**.

---

## **✨ Features**
*   **🔐 Secure Authentication**: Login & Registration with **Password Hashing** (PBKDF2).
*   **📊 Dashboard**: Real-time account balance & recent transaction overview.
*   **💸 Transactions**: Deposit, Withdraw, and Transfer money between accounts.
*   **🎨 Modern UI**: Dark theme with Neon accents using **Qt Style Sheets**.
*   **🧠 Clean Architecture**: UI, Business Logic, and Data layers are fully separated.
*   **🧪 Tested Components**: Unit tests for critical banking logic.

---

## **📂 Project Structure**
```text
OnlineBankingSystem/
│
├── app/               # Entry point & Config
├── core/              # Business Logic (Auth, Transactions)
├── database/          # Database Manager & Schema
├── models/            # OOP Data Models
├── ui/                # PyQt6 Screens (Login, Dashboard, etc.)
├── ui_components/     # Reusable Widgets (Sidebar, Cards)
├── styles/            # Theme Files (.qss)
└── tests/             # Unit Tests
```

---

## **🚀 How to Run (Step-by-Step)**

These steps are simple enough for anyone to follow!

### **1️⃣ Clone the Repository**
Open your terminal (Command Prompt or PowerShell) and run:
```bash
git clone https://github.com/MOHAMMEDFAISALSM/online_banking_system_todo
cd online_banking_system_todo
```

### **2️⃣ Install Dependencies**
You need some libraries like PyQt6 to run the app. Install them automatically:
```bash
pip install -r requirements.txt
```

### **3️⃣ Run the App**
Start the banking system:
```bash
python app/main.py
```
*(The database will be created automatically when you run it for the first time!)*

---

## **🧪 Running Tests**
To verify that the banking logic (Deposits/Withdrawals) is working correctly:
```bash
python tests/test_backend.py
```

---

<br>

### **👤 Author**

**Made with ❤️ by [Mohammed Faisal](https://www.linkedin.com/in/mohammed-faisal-sm-7207b9384/)**

Check out my other projects on [GitHub](https://github.com/MOHAMMEDFAISALSM).

<br>

> *"Learning frameworks makes you employable. Learning architecture makes you irreplaceable."*
