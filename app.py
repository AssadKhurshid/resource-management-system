"""
Main Flask application for Resource Management System
Handles all routes, authentication, and business logic
"""

from flask import Flask, request, jsonify, render_template, redirect, url_for, session
from flask_cors import CORS
from models import db, Student, Interest, Event, Document, Contact, Project
from functools import wraps
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resources.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database and CORS
db.init_app(app)
CORS(app)


# ===== AUTHENTICATION DECORATOR =====
def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'student_id' not in session:
            return jsonify({'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function


# ===== AUTHENTICATION ROUTES =====

@app.route('/api/register', methods=['POST'])
def register():
    """Register a new student"""
    data = request.get_json()
    
    # Validate required fields
    if not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email and password required'}), 400
    
    # Check if student already exists
    if Student.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 409
    
    # Create new student
    student = Student(
        email=data['email'],
        first_name=data.get('first_name'),
        last_name=data.get('last_name')
    )
    student.set_password(data['password'])
    
    # Add interests if provided
    if data.get('interest_ids'):
        interests = Interest.query.filter(Interest.id.in_(data['interest_ids'])).all()
        student.interests = interests
    
    db.session.add(student)
    db.session.commit()
    
    # Log the student in
    session['student_id'] = student.id
    
    return jsonify({
        'message': 'Registration successful',
        'student': student.to_dict()
    }), 201


@app.route('/api/login', methods=['POST'])
def login():
    """Student login"""
    data = request.get_json()
    
    student = Student.query.filter_by(email=data.get('email')).first()
    
    if not student or not student.check_password(data.get('password')):
        return jsonify({'error': 'Invalid credentials'}), 401
    
    # Log the student in
    session['student_id'] = student.id
    student.last_login = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'message': 'Login successful',
        'student': student.to_dict()
    })


@app.route('/api/logout', methods=['POST'])
@login_required
def logout():
    """Student logout"""
    session.pop('student_id', None)
    return jsonify({'message': 'Logout successful'})


# ===== RESOURCE API ROUTES =====

@app.route('/api/interests', methods=['GET'])
def get_interests():
    """Get all available interests"""
    interests = Interest.query.all()
    return jsonify([i.to_dict() for i in interests])


@app.route('/api/recommendations', methods=['GET'])
@login_required
def get_recommendations():
    """Get personalized recommendations based on student interests"""
    student = Student.query.get(session['student_id'])
    
    if not student.interests:
        return jsonify({
            'events': [],
            'documents': [],
            'projects': [],
            'message': 'Please set your interests to get recommendations'
        })
    
    # Get interest IDs for this student
    interest_ids = [i.id for i in student.interests]
    
    # Find matching events
    events = Event.query.join(Event.interests).filter(
        Interest.id.in_(interest_ids)
    ).distinct().all()
    
    # Find matching documents
    documents = Document.query.join(Document.interests).filter(
        Interest.id.in_(interest_ids)
    ).distinct().all()
    
    # Find matching projects
    projects = Project.query.join(Project.interests).filter(
        Interest.id.in_(interest_ids)
    ).distinct().all()
    
    return jsonify({
        'events': [e.to_dict() for e in events],
        'documents': [d.to_dict() for d in documents],
        'projects': [p.to_dict() for p in projects]
    })


@app.route('/api/search', methods=['GET'])
@login_required
def search_resources():
    """Search across all resources"""
    query = request.args.get('q', '')
    resource_type = request.args.get('type', 'all')
    
    results = {}
    
    # Search events
    if resource_type in ['all', 'events']:
        events = Event.query.filter(
            (Event.title.contains(query)) | (Event.description.contains(query))
        ).all()
        results['events'] = [e.to_dict() for e in events]
    
    # Search documents
    if resource_type in ['all', 'documents']:
        documents = Document.query.filter(
            (Document.title.contains(query)) | (Document.description.contains(query))
        ).all()
        results['documents'] = [d.to_dict() for d in documents]
    
    # Search projects
    if resource_type in ['all', 'projects']:
        projects = Project.query.filter(
            (Project.title.contains(query)) | (Project.description.contains(query))
        ).all()
        results['projects'] = [p.to_dict() for p in projects]
    
    # Search contacts
    if resource_type in ['all', 'contacts']:
        contacts = Contact.query.filter(
            (Contact.name.contains(query)) | (Contact.department.contains(query))
        ).all()
        results['contacts'] = [c.to_dict() for c in contacts]
    
    return jsonify(results)


@app.route('/api/events', methods=['GET'])
@login_required
def get_events():
    """Get all events"""
    events = Event.query.all()
    return jsonify([e.to_dict() for e in events])


@app.route('/api/documents', methods=['GET'])
@login_required
def get_documents():
    """Get all documents"""
    documents = Document.query.all()
    return jsonify([d.to_dict() for d in documents])


@app.route('/api/contacts', methods=['GET'])
@login_required
def get_contacts():
    """Get all contacts"""
    contacts = Contact.query.all()
    return jsonify([c.to_dict() for c in contacts])


@app.route('/api/projects', methods=['GET'])
@login_required
def get_projects():
    """Get all projects"""
    projects = Project.query.all()
    return jsonify([p.to_dict() for p in projects])


# ===== WEB UI ROUTES =====

@app.route('/')
def index():
    """Home page"""
    if 'student_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')


@app.route('/login')
def login_page():
    """Login page"""
    return render_template('login.html')


@app.route('/register')
def register_page():
    """Registration page"""
    return render_template('register.html')


@app.route('/dashboard')
@login_required
def dashboard():
    """Student dashboard"""
    return render_template('dashboard.html')


# ===== APPLICATION ENTRY POINT =====

if __name__ == '__main__':
    # Create database tables if they don't exist
    with app.app_context():
        db.create_all()
    
    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)
