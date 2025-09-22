
-- Add new columns needed
ALTER TABLE patient ADD COLUMN last_modified TEXT DEFAULT CURRENT_TIMESTAMP;
ALTER TABLE patient ADD COLUMN last_visit TEXT;

-- TRIGGERS

-- Trigger to update patient.last_modified on INSERT
CREATE TRIGGER IF NOT EXISTS trg_patient_insert AFTER INSERT ON patient
BEGIN
    UPDATE patient SET last_modified = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger to update patient.last_modified on UPDATE
CREATE TRIGGER IF NOT EXISTS trg_patient_update AFTER UPDATE ON patient
BEGIN
    UPDATE patient SET last_modified = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger to update patient.last_visit when appointment is added
CREATE TRIGGER IF NOT EXISTS trg_appointment_insert AFTER INSERT ON appointment
BEGIN
    UPDATE patient SET last_visit = NEW.date WHERE id = NEW.patient_id;
END;

-- Trigger to delete appointments if room is deleted
CREATE TRIGGER IF NOT EXISTS trg_room_delete BEFORE DELETE ON room
BEGIN
    DELETE FROM appointment WHERE room_id = OLD.id;
END;

-- VIEWS

-- View: Upcoming appointments with doctor and patient names
CREATE VIEW IF NOT EXISTS view_upcoming_appointments AS
SELECT
    a.id AS appointment_id,
    p.name AS patient_name,
    d.name AS doctor_name,
    a.date AS appointment_date
FROM appointment a
JOIN patient p ON a.patient_id = p.id
JOIN doctor d ON a.doctor_id = d.id;

-- View: Room occupancy
CREATE VIEW IF NOT EXISTS view_room_occupancy AS
SELECT
    r.room_number,
    p.name AS patient_name,
    a.date AS appointment_date
FROM appointment a
JOIN room r ON a.room_id = r.id
JOIN patient p ON a.patient_id = p.id;

-- View: Doctor workload
CREATE VIEW IF NOT EXISTS view_doctor_workload AS
SELECT
    d.name AS doctor_name,
    COUNT(a.id) AS appointment_count
FROM doctor d
LEFT JOIN appointment a ON d.id = a.doctor_id
GROUP BY d.id;
