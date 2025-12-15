"""
Tests for resource retrieval functionality
"""
import pytest
from models import Student, Interest, Event, Document, Project, Contact
from datetime import datetime, timedelta


@pytest.fixture
def sample_data(db):
    """Create complete test dataset"""
    # Create interests
    ai = Interest(name='AI', description='Artificial Intelligence')
    software = Interest(name='Software Development', description='Programming')
    db.session.add_all([ai, software])
    db.session.commit()
    
    # Create test student with AI interest
    student = Student(email='test@student.de', first_name='Test')
    student.set_password('pass123')
    student.interests = [ai]
    db.session.add(student)
    
    # Create test event
    event = Event(
        title='ML Workshop',
        description='Machine learning basics workshop',
        event_date=datetime.now() + timedelta(days=7),
        location='Room 101',
        capacity=30
    )
    event.interests = [ai]
    db.session.add(event)
    
    # Create test document
    doc = Document(
        title='AI Guide',
        description='Introduction to AI concepts',
        document_type='Tutorial',
        file_path='/docs/ai_guide.pdf'
    )
    doc.interests = [ai]
    db.session.add(doc)
    
    # Create test project
    project = Project(
        title='Smart System',
        description='AI-powered application',
        year=2024,
        status='Ongoing'
    )
    project.interests = [ai]
    db.session.add(project)
    
    # Create test contact
    contact = Contact(
        name='Dr. Smith',
        role='Professor',
        department='AI',
        email='smith@institute.de'
    )
    db.session.add(contact)
    
    db.session.commit()
    
    return {
        'ai': ai,
        'software': software,
        'student': student,
        'event': event,
        'document': doc,
        'project': project,
        'contact': contact
    }


def test_get_interests(client, db, sample_data):
    """Test retrieving all interests"""
    response = client.get('/api/interests')
    assert response.status_code == 200
    
    data = response.get_json()
    assert len(data) >= 2
    assert any(i['name'] == 'AI' for i in data)


def test_recommendations_require_auth(client, db):
    """Test recommendations endpoint requires authentication"""
    response = client.get('/api/recommendations')
    assert response.status_code == 401


def test_recommendations_based_on_interests(client, db, sample_data):
    """Test recommendations match student interests"""
    # Login first
    client.post('/api/login', json={
        'email': 'test@student.de',
        'password': 'pass123'
    })
    
    response = client.get('/api/recommendations')
    assert response.status_code == 200
    
    data = response.get_json()
    assert 'events' in data
    assert 'documents' in data
    assert 'projects' in data
    
    # Should find AI-related resources
    assert len(data['events']) > 0
    assert data['events'][0]['title'] == 'ML Workshop'


def test_search_functionality(client, db, sample_data):
    """Test search across resources"""
    # Login
    client.post('/api/login', json={
        'email': 'test@student.de',
        'password': 'pass123'
    })
    
    response = client.get('/api/search?q=AI')
    assert response.status_code == 200
    
    data = response.get_json()
    # Should find AI-related resources
    assert 'documents' in data


def test_get_all_events(client, db, sample_data):
    """Test retrieving all events"""
    # Login
    client.post('/api/login', json={
        'email': 'test@student.de',
        'password': 'pass123'
    })
    
    response = client.get('/api/events')
    assert response.status_code == 200
    
    data = response.get_json()
    assert len(data) >= 1
    assert data[0]['title'] == 'ML Workshop'


def test_get_all_documents(client, db, sample_data):
    """Test retrieving all documents"""
    # Login
    client.post('/api/login', json={
        'email': 'test@student.de',
        'password': 'pass123'
    })
    
    response = client.get('/api/documents')
    assert response.status_code == 200
    
    data = response.get_json()
    assert len(data) >= 1


def test_get_all_contacts(client, db, sample_data):
    """Test retrieving all contacts"""
    # Login
    client.post('/api/login', json={
        'email': 'test@student.de',
        'password': 'pass123'
    })
    
    response = client.get('/api/contacts')
    assert response.status_code == 200
    
    data = response.get_json()
    assert len(data) >= 1
    assert data[0]['name'] == 'Dr. Smith'


def test_protected_routes_require_auth(client, db):
    """Test that all resource endpoints require authentication"""
    endpoints = ['/api/events', '/api/documents', '/api/contacts', '/api/projects', '/api/search?q=test']
    
    for endpoint in endpoints:
        response = client.get(endpoint)
        assert response.status_code == 401, f"Endpoint {endpoint} should require authentication"