import pytest
from app import app, db, Employee

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_employee_creation(client):
    """Test creating a new employee via POST"""
    response = client.post('/employees', data={
        'employee_id': 'TEST01',
        'full_name': 'Test User',
        'email': 'test@example.com',
        'department': 'IT'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b"Employee added successfully!" in response.data
    
    with app.app_context():
        user = Employee.query.filter_by(employee_id='TEST01').first()
        assert user is not None
        assert user.full_name == 'Test User'

def test_duplicate_employee_id(client):
    """Test that duplicate employee IDs are rejected"""
    client.post('/employees', data={
        'employee_id': 'EMP001',
        'full_name': 'User 1',
        'email': 'u1@example.com',
        'department': 'HR'
    })
    
    response = client.post('/employees', data={
        'employee_id': 'EMP001', # Duplicate
        'full_name': 'User 2',
        'email': 'u2@example.com',
        'department': 'IT'
    }, follow_redirects=True)
    
    assert b"Error: Employee ID EMP001 already exists." in response.data

def test_attendance_route_access(client):
    """Test that the attendance page loads"""
    response = client.get('/attendance')
    assert response.status_code == 200
    assert b"Log Attendance" in response.data
