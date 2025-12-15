"""
Tests for authentication functionality
"""
import pytest
from models import Student, Interest


@pytest.fixture
def sample_interests(db):
    """Create sample interests for testing"""
    ai = Interest(name='AI', description='Artificial Intelligence')
    software = Interest(name='Software', description='Software Development')
    db.session.add_all([ai, software])
    db.session.commit()
    return {'ai': ai, 'software': software}


def test_registration_success(client, db, sample_interests):
    """Test successful student registration"""
    response = client.post('/api/register', json={
        'email': 'test@student.de',
        'password': 'securepass123',
        'first_name': 'Test',
        'last_name': 'Student',
        'interest_ids': [sample_interests['ai'].id]
    })
    
    assert response.status_code == 201
    data = response.get_json()
    assert 'student' in data
    assert data['student']['email'] == 'test@student.de'
    assert data['student']['first_name'] == 'Test'


def test_registration_duplicate_email(client, db, sample_interests):
    """Test that duplicate email registration fails"""
    # First registration
    client.post('/api/register', json={
        'email': 'test@student.de',
        'password': 'pass123',
        'first_name': 'Test',
        'last_name': 'User'
    })
    
    # Duplicate registration
    response = client.post('/api/register', json={
        'email': 'test@student.de',
        'password': 'differentpass',
        'first_name': 'Another',
        'last_name': 'User'
    })
    
    assert response.status_code == 409
    data = response.get_json()
    assert 'error' in data
    assert 'already registered' in data['error'].lower()


def test_registration_missing_fields(client, db):
    """Test registration fails without required fields"""
    response = client.post('/api/register', json={
        'email': 'test@student.de'
        # Missing password
    })
    
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data


def test_login_success(client, db, sample_interests):
    """Test successful login"""
    # Register first
    client.post('/api/register', json={
        'email': 'test@student.de',
        'password': 'securepass123',
        'first_name': 'Test',
        'last_name': 'User'
    })
    
    # Logout
    client.post('/api/logout')
    
    # Login
    response = client.post('/api/login', json={
        'email': 'test@student.de',
        'password': 'securepass123'
    })
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'student' in data
    assert data['student']['email'] == 'test@student.de'


def test_login_invalid_credentials(client, db):
    """Test login fails with wrong credentials"""
    response = client.post('/api/login', json={
        'email': 'nonexistent@student.de',
        'password': 'wrongpass'
    })
    
    assert response.status_code == 401
    data = response.get_json()
    assert 'error' in data


def test_login_wrong_password(client, db, sample_interests):
    """Test login fails with correct email but wrong password"""
    # Register first
    client.post('/api/register', json={
        'email': 'test@student.de',
        'password': 'correctpass',
        'first_name': 'Test',
        'last_name': 'User'
    })
    
    # Logout
    client.post('/api/logout')
    
    # Try login with wrong password
    response = client.post('/api/login', json={
        'email': 'test@student.de',
        'password': 'wrongpass'
    })
    
    assert response.status_code == 401


def test_logout(client, db, sample_interests):
    """Test logout functionality"""
    # Register and login
    client.post('/api/register', json={
        'email': 'test@student.de',
        'password': 'pass123',
        'first_name': 'Test',
        'last_name': 'User'
    })
    
    # Logout
    response = client.post('/api/logout')
    assert response.status_code == 200
    
    # Try accessing protected route (should fail)
    response = client.get('/api/recommendations')
    assert response.status_code == 401


def test_password_hashing(app, db):
    """Test that passwords are properly hashed"""
    student = Student(email='test@student.de', first_name='Test')
    student.set_password('mypassword')
    
    # Password should be hashed
    assert student.password_hash != 'mypassword'
    assert len(student.password_hash) > 20  # Hashed passwords are long
    
    # Should be able to verify correct password
    assert student.check_password('mypassword')
    
    # Should fail with wrong password
    assert not student.check_password('wrongpassword')