# 🔐 Django-Based Cybersecurity Log Analyzer with Threat Detection

A backend system built using **Django** to analyze security logs, detect suspicious login activities, and provide actionable insights through APIs and a dashboard.

---

## 🚀 Features

* 📥 Upload security logs via CSV
* 🛡️ Detect suspicious login activity using rule-based risk scoring
* 🚨 Identify high-risk IP addresses
* ⏱️ Analyze peak attack hours
* 🔐 Block IPs based on risk level
* 📊 Visualize login trends using dashboard (Matplotlib / Chart.js)

---

## 🧰 Tech Stack

* **Backend:** Django
* **Database:** SQLite / MySQL
* **Data Processing:** Pandas
* **Visualization:** Matplotlib / Chart.js
* **Version Control:** Git & GitHub

---

## 📁 Project Structure

```
Security_project/
│
├── analyzer/
│   ├── models.py
│   ├── views.py
│   ├── templates/
│   │   ├── upload.html
│   │   └── dashboard.html
│
├── config/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
├── logs.csv
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/DJANGO_based_SecurityLog_Analyzer.git
cd DJANGO_based_SecurityLog_Analyzer
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install django pandas matplotlib
```

### 4️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Start Server

```bash
python manage.py runserver
```

---

## 📌 API Endpoints

| Endpoint              | Method | Description          |
| --------------------- | ------ | -------------------- |
| `/upload-logs/`       | POST   | Upload CSV logs      |
| `/detect-threat/?ip=` | GET    | Detect risk for IP   |
| `/suspicious-ips/`    | GET    | List high-risk IPs   |
| `/peak-attack-time/`  | GET    | Get peak attack hour |
| `/block-ip/?ip=`      | GET    | Block high-risk IP   |
| `/dashboard/`         | GET    | View dashboard       |

---

## 📄 Sample CSV Format

```
ip_address,username,status,timestamp
192.168.1.1,admin,FAILED,2026-04-09T10:30:00
```

---

## 🧠 How It Works

* Logs are uploaded via CSV and stored in the database
* System analyzes login attempts using predefined rules
* Risk levels (LOW, MEDIUM, HIGH) are assigned based on failed attempts
* APIs provide insights like suspicious IPs and peak attack time
* Dashboard visualizes login trends

---

## 📈 Future Enhancements

* Add JWT Authentication
* Deploy on AWS / Cloud
* Real-time log monitoring
* Advanced anomaly detection using ML

---

## 👨‍💻 Author

**Santhosh Kumar Malepati**
📧 [malepatisanthoshkumar1003@gmail.com](mailto:malepatisanthoshkumar1003@gmail.com)
🔗 LinkedIn | GitHub

---

## ⭐ Acknowledgements

This project was built as part of backend development learning using Django and real-world security use cases.

---
