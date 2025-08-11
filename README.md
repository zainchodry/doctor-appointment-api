# 🏥 Doctor Appointment Booking API

A **FastAPI**-based backend for managing doctors, patients, appointments, and prescriptions.

---

## 📖 Overview
This API allows users to register as doctors or patients, manage profiles, book and cancel appointments, and issue prescriptions.  
It uses **JWT authentication**, **async SQLAlchemy ORM**, and **PostgreSQL**.

---

## 📂 Project Structure

```
app/
│
├── main.py                  # FastAPI application entry point
├── database.py              # Async database connection and session
├── models.py                # SQLAlchemy models
├── schemas.py               # Pydantic schemas for request/response
├── routes/
│   ├── auth.py              # Authentication routes
│   ├── doctor.py            # Doctor profile routes
│   ├── appointment.py       # Appointment booking/cancellation routes
│   └── prescription.py      # Prescription management routes
└── utils/
    ├── jwt_handler.py       # JWT token creation and validation
    └── password_handler.py  # Password hashing & verification
```

---

## 🚀 Features
- User authentication with JWT
- Doctor profile creation and management
- Patients can book appointments with doctors
- Time conflict prevention for double booking
- Appointment cancellation
- Doctors can create prescriptions for patients

---

## 🛠 Tech Stack
- **Language:** Python 3.10+
- **Framework:** FastAPI
- **Database:** PostgreSQL (can be replaced with MySQL/SQLite)
- **ORM:** SQLAlchemy (Async) + Alembic migrations
- **Authentication:** JWT (via python-jose)
- **Validation:** Pydantic

---

## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/zainchodry/doctor-appointment-api.git
cd doctor-appointment-api
```

### 2️⃣ Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure environment variables
Create a `.env` file in the root directory:

```
DATABASE_URL=postgresql+asyncpg://username:password@localhost/db_name
JWT_SECRET=your_jwt_secret
JWT_ALGORITHM=HS256
```

### 5️⃣ Run database migrations (if using Alembic)
```bash
alembic upgrade head
```

### 6️⃣ Start the server
```bash
uvicorn app.main:app --reload
```

---

## 📌 API Endpoints

### 🔐 Authentication
| Method | Endpoint        | Description |
|--------|----------------|-------------|
| POST   | /auth/register  | Register new user |
| POST   | /auth/login     | Login and get JWT token |

### 👨‍⚕️ Doctor
| Method | Endpoint        | Description |
|--------|----------------|-------------|
| POST   | /doctors/       | Create doctor profile |
| GET    | /doctors/{id}   | Get doctor profile |

### 📅 Appointments
| Method | Endpoint             | Description |
|--------|---------------------|-------------|
| POST   | /appointments/       | Book an appointment |
| GET    | /appointments/me     | Get my appointments |
| PATCH  | /appointments/{id}/cancel | Cancel an appointment |

### 💊 Prescriptions
| Method | Endpoint         | Description |
|--------|-----------------|-------------|
| POST   | /prescriptions/  | Create prescription |
| GET    | /prescriptions/{patient_id} | Get prescriptions for a patient |

---

## 🧪 Running Tests
```bash
pytest
```

---

## 📜 License
This project is licensed under the MIT License.