from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    disease = db.Column(db.String(200), nullable=False)
    appointments = db.relationship('Appointment', backref='patient', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Patient {self.id}: {self.name}>'

class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialty = db.Column(db.String(100), nullable=False)
    appointments = db.relationship('Appointment', backref='doctor', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Doctor {self.id}: {self.name}>'

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_number = db.Column(db.String(20), unique=True, nullable=False)
    ward = db.Column(db.String(50), nullable=False)
    appointments = db.relationship('Appointment', backref='room', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Room {self.id}: {self.room_number}>'

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id', ondelete='CASCADE'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id', ondelete='CASCADE'), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('room.id', ondelete='CASCADE'), nullable=False)
    date = db.Column(db.String(20), nullable=False) # Store as YYYY-MM-DD string for simplicity

    def __repr__(self):
        return f'<Appointment {self.id} on {self.date}>'