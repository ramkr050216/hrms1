import os
from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Employee, Attendance
from datetime import datetime
import re

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hrms.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev-key-12345-hr-lite'

db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

@app.route('/')
def index():
    return redirect(url_for('employees'))

@app.route('/employees', methods=['GET', 'POST'])
def employees():
    if request.method == 'POST':
        emp_id = request.form.get('employee_id').strip()
        name = request.form.get('full_name').strip()
        email = request.form.get('email').strip()
        dept = request.form.get('department').strip()

        # Validation
        if not emp_id or not name or not email or not dept:
            flash("All fields are required.", "danger")
        elif not is_valid_email(email):
            flash("Invalid email format.", "danger")
        elif Employee.query.filter_by(employee_id=emp_id).first():
            flash(f"Error: Employee ID {emp_id} already exists.", "danger")
        else:
            new_emp = Employee(employee_id=emp_id, full_name=name, email=email, department=dept)
            try:
                db.session.add(new_emp)
                db.session.commit()
                flash("Employee added successfully!", "success")
            except Exception as e:
                db.session.rollback()
                flash(f"An error occurred: {str(e)}", "danger")

        return redirect(url_for('employees'))

    all_employees = Employee.query.order_by(Employee.id.desc()).all()
    return render_template('employees.html', employees=all_employees)

@app.route('/employees/delete/<int:id>')
def delete_employee(id):
    emp = Employee.query.get_or_404(id)
    try:
        db.session.delete(emp)
        db.session.commit()
        flash("Employee record deleted.", "info")
    except Exception as e:
        db.session.rollback()
        flash(f"Error deleting record: {str(e)}", "danger")
    return redirect(url_for('employees'))

@app.route('/attendance', methods=['GET', 'POST'])
def attendance():
    if request.method == 'POST':
        emp_db_id = request.form.get('employee_db_id')
        date_str = request.form.get('date')
        status = request.form.get('status')

        if not emp_db_id or not date_str or not status:
            flash("All fields are required for attendance logging.", "danger")
        else:
            try:
                att_date = datetime.strptime(date_str, '%Y-%m-%d').date()
                # Check for existing record for same employee and date
                existing = Attendance.query.filter_by(employee_db_id=emp_db_id, date=att_date).first()
                if existing:
                    existing.status = status
                    flash("Existing attendance record updated.", "info")
                else:
                    new_attendance = Attendance(employee_db_id=emp_db_id, date=att_date, status=status)
                    db.session.add(new_attendance)
                    flash("Attendance logged successfully!", "success")
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                flash(f"Error logging attendance: {str(e)}", "danger")

        return redirect(url_for('attendance'))

    all_attendance = Attendance.query.order_by(Attendance.date.desc()).all()
    all_employees = Employee.query.all()
    return render_template('attendance.html', attendance_records=all_attendance, employees=all_employees)

if __name__ == '__main__':
    app.run(debug=True)
