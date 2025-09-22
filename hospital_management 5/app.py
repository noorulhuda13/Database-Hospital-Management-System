from flask import Flask, render_template, request, redirect, url_for
from models import db, Patient, Doctor, Room, Appointment
from sqlalchemy import or_
from sqlalchemy.orm import joinedload # Import joinedload for eager loading

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
@app.route('/index')
def index():
    search_query = request.args.get('search_query', '').strip()

    if search_query:
        patients = Patient.query.filter(
            or_(
                Patient.name.ilike(f'%{search_query}%'),
                Patient.disease.ilike(f'%{search_query}%')
            )
        ).all()
    else:
        patients = Patient.query.all()

    return render_template('index.html', patients=patients)

@app.route('/patients')
def patients():
    query = request.args.get('query', '').strip()
    if query:
        patients_list = Patient.query.filter(
            or_(
                Patient.name.ilike(f'%{query}%'),
                Patient.disease.ilike(f'%{query}%')
            )
        ).all()
    else:
        patients_list = Patient.query.all()
    return render_template('patients.html', patients=patients_list)

@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        disease = request.form['disease']
        new_patient = Patient(name=name, age=age, disease=disease)
        db.session.add(new_patient)
        db.session.commit()
        return redirect(url_for('patients'))
    return render_template('add_patient.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):
    patient = Patient.query.get_or_404(id)
    if request.method == 'POST':
        patient.name = request.form['name']
        patient.age = request.form['age']
        patient.disease = request.form['disease']
        db.session.commit()
        return redirect(url_for('patients'))
    return render_template('add_patient.html', patient=patient)

@app.route('/delete/<int:id>')
def delete_patient(id):
    patient = Patient.query.get_or_404(id)
    db.session.delete(patient)
    db.session.commit()
    return redirect(url_for('patients'))

@app.route('/doctors')
def show_doctors():
    query = request.args.get('query', '').strip()
    if query:
        doctors = Doctor.query.filter(
            or_(
                Doctor.name.ilike(f'%{query}%'),
                Doctor.specialty.ilike(f'%{query}%')
            )
        ).all()
    else:
        doctors = Doctor.query.all()
    return render_template('doctors.html', doctors=doctors)

@app.route('/doctors/add', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        name = request.form['name']
        specialty = request.form['specialty']
        doctor = Doctor(name=name, specialty=specialty)
        db.session.add(doctor)
        db.session.commit()
        return redirect(url_for('show_doctors'))
    return render_template('add_doctor.html')

@app.route('/doctors/edit/<int:id>', methods=['GET', 'POST'])
def edit_doctor(id):
    doctor = Doctor.query.get_or_404(id)
    if request.method == 'POST':
        doctor.name = request.form['name']
        doctor.specialty = request.form['specialty']
        db.session.commit()
        return redirect(url_for('show_doctors'))
    return render_template('add_doctor.html', doctor=doctor)

@app.route('/doctors/delete/<int:id>')
def delete_doctor(id):
    doctor = Doctor.query.get_or_404(id)
    db.session.delete(doctor)
    db.session.commit()
    return redirect(url_for('show_doctors'))

@app.route('/rooms')
def show_rooms():
    query = request.args.get('query', '').strip()
    if query:
        rooms = Room.query.filter(
            or_(
                Room.room_number.ilike(f'%{query}%'),
                Room.ward.ilike(f'%{query}%')
            )
        ).all()
    else:
        rooms = Room.query.all()
    return render_template('rooms.html', rooms=rooms)

@app.route('/rooms/add', methods=['GET', 'POST'])
def add_room():
    if request.method == 'POST':
        room_number = request.form['room_number']
        ward = request.form['ward']
        room = Room(room_number=room_number, ward=ward)
        db.session.add(room)
        db.session.commit()
        return redirect(url_for('show_rooms'))
    return render_template('add_room.html')

@app.route('/rooms/edit/<int:id>', methods=['GET', 'POST'])
def edit_room(id):
    room = Room.query.get_or_404(id)
    if request.method == 'POST':
        room.room_number = request.form['room_number']
        room.ward = request.form['ward']
        db.session.commit()
        return redirect(url_for('show_rooms'))
    return render_template('add_room.html', room=room)

@app.route('/rooms/delete/<int:id>')
def delete_room(id):
    room = Room.query.get_or_404(id)
    db.session.delete(room)
    db.session.commit()
    return redirect(url_for('show_rooms'))

@app.route('/appointments')
def show_appointments():
    query_param = request.args.get('query', '').strip()

    # Eager load patient, doctor, and room relationships to avoid lazy loading issues
    base_query = Appointment.query.options(
        joinedload(Appointment.patient),
        joinedload(Appointment.doctor),
        joinedload(Appointment.room)
    )

    if query_param:
        # If there's a search query, apply filters to the eagerly loaded query
        appointments = base_query.join(Patient).join(Doctor).join(Room).filter(
            or_(
                Patient.name.ilike(f'%{query_param}%'),
                Doctor.name.ilike(f'%{query_param}%'),
                Room.room_number.ilike(f'%{query_param}%'),
                Appointment.date.ilike(f'%{query_param}%')
            )
        ).all()
    else:
        # If no search query, just get all appointments with eager loaded relationships
        appointments = base_query.all()
        
    return render_template('appointments.html', appointments=appointments)

@app.route('/appointments/add', methods=['GET', 'POST'])
def add_appointment():
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    rooms = Room.query.all()
    if request.method == 'POST':
        appointment = Appointment(
            patient_id=request.form['patient_id'],
            doctor_id=request.form['doctor_id'],
            room_id=request.form['room_id'],
            date=request.form['date']
        )
        db.session.add(appointment)
        db.session.commit()
        return redirect(url_for('show_appointments'))
    return render_template('add_appointment.html', patients=patients, doctors=doctors, rooms=rooms)

@app.route('/appointments/edit/<int:id>', methods=['GET', 'POST'])
def edit_appointment(id):
    appt = Appointment.query.get_or_404(id)
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    rooms = Room.query.all()
    if request.method == 'POST':
        appt.patient_id = request.form['patient_id']
        appt.doctor_id = request.form['doctor_id']
        appt.room_id = request.form['room_id']
        appt.date = request.form['date']
        db.session.commit()
        return redirect(url_for('show_appointments'))
    return render_template('add_appointment.html', appointment=appt, patients=patients, doctors=doctors, rooms=rooms)


@app.route('/appointments/delete/<int:id>')
def delete_appointment(id):
    appt = Appointment.query.get_or_404(id)
    db.session.delete(appt)
    db.session.commit()
    return redirect(url_for('show_appointments'))


if __name__ == '__main__':
    app.run(debug=True)