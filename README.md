
# 🏥 Hospital Management System

## 📌 Project Overview
This project is a **web-based Hospital Management System (HMS)** designed to **streamline hospital operations** such as patient management, doctor scheduling, room allocation, and appointment booking.  
The system ensures **real-time updates and data consistency** through the use of **triggers, transactions, and views** in an SQLite database.

---

## 🎯 Objectives
- Streamline hospital operations.
- Manage patient details.
- Handle doctor scheduling.
- Manage room allocation.
- Manage appointment booking.
- Ensure data consistency using triggers, transactions, and views.

---

## 🛠️ Tools & Technologies
- **Frontend:** HTML, CSS, Jinja2 Templates (via Flask)
- **Backend:** Python (Flask)
- **Database:** SQLite

---

## 🌟 Key Features
### **1. Patient Management**
- Add new patients.
- Display existing patients.
- Edit patient details.

### **2. Doctor Management**
- Add new doctors.
- Display existing doctors.

### **3. Appointment Management**
- Add new appointments.
- Display existing appointments.

### **4. Room Management**
- Add new rooms.
- Display existing rooms.

### **5. Data Consistency**
- **Triggers**
  - Auto-update `last_modified` when a patient is inserted/updated.
  - Auto-update `last_visit` when an appointment is inserted.
  - Auto-delete appointments when a room is deleted.
- **Transactions**
  - Critical operations wrapped in `BEGIN ... COMMIT` to ensure rollback safety.
- **Views**
  - `view_upcoming_appointments`: Shows all upcoming appointments.
  - `view_room_occupancy`: Displays room occupancy status.
  - `view_doctor_workload`: Displays each doctor’s workload.

### **6. User Interface**
- Responsive form-based entry.
- Table-based data listings.
- Reusable templates via `base.html`.

---

## 🗄️ Database Structure
### **Tables**
- `PATIENT`
- `DOCTOR`
- `ROOM`
- `APPOINTMENT`

### **Relationships**
- `APPOINTMENT` has foreign keys to `PATIENT`, `DOCTOR`, and `ROOM`.
- A **patient** can have multiple appointments.
- A **doctor** can attend multiple appointments.
- A **room** can host multiple appointments.

---

## 📁 Project Files
| File Name            | Description                         |
|----------------------|-------------------------------------|
| `index.html`         | Dashboard / landing page            |
| `patients.html`      | Patient management interface        |
| `add_patient.html`   | Form to add new patient             |
| `edit_patient.html`  | Form to edit patient details        |
| `doctors.html`       | Doctor management interface         |
| `add_doctor.html`    | Form to add new doctor              |
| `appointments.html`  | Appointment management interface    |
| `add_appointment.html`| Form to add new appointment        |
| `rooms.html`         | Room management interface           |
| `add_room.html`      | Form to add new room                |
| `app.py`             | Backend logic and SQLite queries    |

---

## 🔗 ER Diagram
> *The ER diagram illustrates relationships between Patients, Doctors, Rooms, and Appointments.*

---

## 🚀 Getting Started

### **1. Clone the repository**
```bash
git clone https://github.com/your-username/hospital-management-system.git
cd hospital-management-system
```

### **2. Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### **3. Install dependencies**
```bash
pip install -r requirements.txt
```

### **4. Run the application**
```bash
python app.py
```

### **5. Open in browser**
Go to:  
```
http://127.0.0.1:5000/
```

---

## 📌 Conclusion
This **Hospital Management System** provides a reliable and efficient solution to streamline hospital administration.  
By leveraging **SQLite**, **Flask**, and **Jinja2 templates**, it ensures a responsive and user-friendly experience while maintaining **data integrity** with advanced features like **triggers, transactions, and views**.

---

## ✍️ Author
**Noor-ul-Huda**  
FA23-BCE-082
