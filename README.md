# 📍 Location-Based Attendance System

A full-stack attendance system that verifies student presence using GPS location and distance calculation.

---

## 🚀 Project Overview

This project is a **location-based attendance system** where:

* Teachers can start an attendance session
* Students can sign attendance using their device location
* The system validates attendance based on **distance and GPS accuracy**

---

## 🧠 How It Works

1. A teacher starts an attendance session for a course
2. A student selects their identity and active course
3. The system collects the student’s GPS location
4. Backend calculates the distance between:

   * Student location
   * Course location
5. Attendance is accepted or rejected based on:

   * Distance threshold
   * GPS accuracy

---

## ⚙️ Tech Stack

### Backend

* Python (FastAPI)
* SQLAlchemy
* SQLite
* Geopy (distance calculation)

### Frontend

* React (Vite)
* Axios

---

## 📁 Project Structure

```
location_attendance_demo/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── database.py
│   │   └── utils.py
│   └── attendance.db
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── index.css
│   │   └── api/
│   │       └── api.js
│
└── README.md
```

---

## 🔥 Features

* ✅ Course management
* ✅ Student management
* ✅ Attendance session control
* ✅ GPS-based attendance validation
* ✅ Distance calculation (Geodesic)
* ✅ Accuracy filtering
* ✅ Duplicate attendance prevention
* ✅ Real-time frontend integration

---

## 📡 API Endpoints

### Courses

* `POST /courses` → Create course
* `GET /courses` → List courses

### Students

* `POST /students` → Create student
* `GET /students` → List students

### Sessions

* `POST /sessions/start/{course_id}` → Start attendance
* `POST /sessions/stop/{course_id}` → Stop attendance
* `GET /sessions/active` → Get active sessions

### Attendance

* `POST /attendance/sign` → Sign attendance

---

## 🧪 Example Request

```json
POST /attendance/sign

{
  "student_id": 1,
  "course_id": 1,
  "lat": 40.422737,
  "lon": 26.683306,
  "accuracy": 10
}
```

---

## 📊 Decision Logic

Attendance is accepted if:

* Distance ≤ allowed radius
* GPS accuracy is within acceptable threshold

Otherwise, attendance is rejected.

---

## ⚠️ Important Note

GPS accuracy may vary depending on device:

* 📱 Mobile devices → high accuracy
* 💻 Desktop/laptop → low accuracy (Wi-Fi based)

For best results, test using a mobile device.

---

## ▶️ How to Run

### Backend

```bash
cd backend
pip install fastapi uvicorn sqlalchemy geopy
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:

```
http://localhost:5173
```

---

## 🎯 Future Improvements

* QR Code integration
* Authentication system (JWT)
* Mobile app (React Native)
* Fake GPS detection
* Session time limits
* Advanced UI dashboard

---

## 👨‍💻 Author

Developed as a full-stack project combining backend logic and real-world GPS validation.

---

## 📌 License

This project is for educational and demonstration purposes.
