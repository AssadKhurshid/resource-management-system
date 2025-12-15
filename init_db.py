"""
Database initialization script
Creates tables and populates with sample data
"""

from app import app, db
from models import Student, Interest, Event, Document, Contact, Project
from datetime import datetime, timedelta

def init_database():
    """Initialize database with schema and seed data"""
    with app.app_context():
        print("Dropping existing tables...")
        db.drop_all()
        
        print("Creating new tables...")
        db.create_all()
        
        print("\n1. Creating interests...")
        interests_data = [
            ('AI', 'Artificial Intelligence and Machine Learning'),
            ('Software Development', 'Programming and software engineering'),
            ('Semantic Ontology', 'Knowledge representation and semantic web'),
            ('Business', 'Business strategy and entrepreneurship'),
            ('Data Science', 'Data analysis and statistical modeling'),
            ('Research', 'Academic research and publications'),
            ('Innovation', 'Innovation management and creative thinking'),
            ('Cybersecurity', 'Information security and privacy'),
        ]
        
        interests = {}
        for name, desc in interests_data:
            interest = Interest(name=name, description=desc)
            db.session.add(interest)
            interests[name] = interest
        
        db.session.commit()
        print(f"   ✓ Created {len(interests)} interests")
        
        print("\n2. Creating sample events...")
        events_data = [
            {
                'title': 'Machine Learning Workshop: Deep Learning Fundamentals',
                'description': 'Hands-on workshop covering neural networks, CNNs, and RNNs with practical examples',
                'event_date': datetime.now() + timedelta(days=7),
                'location': 'Lab Room 301',
                'capacity': 30,
                'interests': ['AI', 'Data Science']
            },
            {
                'title': 'Software Architecture Best Practices',
                'description': 'Learn modern software architecture patterns including microservices and event-driven design',
                'event_date': datetime.now() + timedelta(days=14),
                'location': 'Conference Hall A',
                'capacity': 50,
                'interests': ['Software Development']
            },
            {
                'title': 'Ontology Engineering and Knowledge Graphs',
                'description': 'Introduction to semantic web technologies and building knowledge graphs',
                'event_date': datetime.now() + timedelta(days=21),
                'location': 'Seminar Room 102',
                'capacity': 25,
                'interests': ['Semantic Ontology', 'Research']
            },
            {
                'title': 'Innovation Lab: From Idea to Startup',
                'description': 'Workshop on transforming research ideas into viable business ventures',
                'event_date': datetime.now() + timedelta(days=10),
                'location': 'Innovation Hub',
                'capacity': 40,
                'interests': ['Business', 'Innovation']
            },
            {
                'title': 'Cybersecurity Threat Modeling Workshop',
                'description': 'Learn to identify and mitigate security threats in software systems',
                'event_date': datetime.now() + timedelta(days=28),
                'location': 'Security Lab',
                'capacity': 20,
                'interests': ['Cybersecurity', 'Software Development']
            }
        ]
        
        for event_data in events_data:
            event = Event(
                title=event_data['title'],
                description=event_data['description'],
                event_date=event_data['event_date'],
                location=event_data['location'],
                capacity=event_data['capacity']
            )
            event.interests = [interests[i] for i in event_data['interests']]
            db.session.add(event)
        
        db.session.commit()
        print(f"   ✓ Created {len(events_data)} events")
        
        print("\n3. Creating sample documents...")
        documents_data = [
            {
                'title': 'Student Enrollment Guide 2024',
                'description': 'Complete guide for student enrollment procedures',
                'document_type': 'Administrative',
                'file_path': '/docs/enrollment_guide.pdf',
                'interests': []
            },
            {
                'title': 'AI Ethics Research Paper',
                'description': 'Research paper on ethical considerations in AI development',
                'document_type': 'Research',
                'file_path': '/docs/ai_ethics_paper.pdf',
                'interests': ['AI', 'Research']
            },
            {
                'title': 'Python Best Practices Guide',
                'description': 'Comprehensive guide to Python coding standards',
                'document_type': 'Technical',
                'file_path': '/docs/python_guide.pdf',
                'interests': ['Software Development', 'Data Science']
            },
            {
                'title': 'Knowledge Graph Tutorial',
                'description': 'Step-by-step tutorial on building knowledge graphs',
                'document_type': 'Tutorial',
                'file_path': '/docs/knowledge_graph_tutorial.pdf',
                'interests': ['Semantic Ontology']
            },
            {
                'title': 'Business Model Canvas Template',
                'description': 'Template for developing business models',
                'document_type': 'Template',
                'file_path': '/docs/business_model_canvas.pdf',
                'interests': ['Business', 'Innovation']
            }
        ]
        
        for doc_data in documents_data:
            document = Document(
                title=doc_data['title'],
                description=doc_data['description'],
                document_type=doc_data['document_type'],
                file_path=doc_data['file_path']
            )
            if doc_data['interests']:
                document.interests = [interests[i] for i in doc_data['interests']]
            db.session.add(document)
        
        db.session.commit()
        print(f"   ✓ Created {len(documents_data)} documents")
        
        print("\n4. Creating sample contacts...")
        contacts_data = [
            {
                'name': 'Dr. Sarah Mueller',
                'role': 'Head of AI Research',
                'department': 'Artificial Intelligence',
                'email': 'sarah.mueller@institute.de',
                'phone': '+49 123 456 7890',
                'office_location': 'Building A, Room 305'
            },
            {
                'name': 'Prof. Michael Schmidt',
                'role': 'Software Engineering Professor',
                'department': 'Computer Science',
                'email': 'michael.schmidt@institute.de',
                'phone': '+49 123 456 7891',
                'office_location': 'Building B, Room 201'
            },
            {
                'name': 'Dr. Anna Weber',
                'role': 'Business Development Manager',
                'department': 'Innovation & Entrepreneurship',
                'email': 'anna.weber@institute.de',
                'phone': '+49 123 456 7892',
                'office_location': 'Innovation Hub, Room 101'
            },
            {
                'name': 'Thomas Klein',
                'role': 'Student Affairs Coordinator',
                'department': 'Administration',
                'email': 'thomas.klein@institute.de',
                'phone': '+49 123 456 7893',
                'office_location': 'Main Building, Room 102'
            }
        ]
        
        for contact_data in contacts_data:
            contact = Contact(**contact_data)
            db.session.add(contact)
        
        db.session.commit()
        print(f"   ✓ Created {len(contacts_data)} contacts")
        
        print("\n5. Creating sample projects...")
        projects_data = [
            {
                'title': 'Automated Medical Diagnosis System',
                'description': 'ML-based system for assisting medical diagnosis using patient data',
                'year': 2023,
                'status': 'Completed',
                'interests': ['AI', 'Data Science', 'Research']
            },
            {
                'title': 'Semantic Search Engine for Academic Papers',
                'description': 'Knowledge graph-based search engine for research publications',
                'year': 2024,
                'status': 'Ongoing',
                'interests': ['Semantic Ontology', 'Software Development']
            },
            {
                'title': 'Smart Campus Energy Management',
                'description': 'IoT and AI-driven system for optimizing campus energy consumption',
                'year': 2023,
                'status': 'Completed',
                'interests': ['AI', 'Innovation']
            },
            {
                'title': 'Blockchain-based Academic Credential System',
                'description': 'Secure credential verification system using blockchain technology',
                'year': 2024,
                'status': 'Ongoing',
                'interests': ['Cybersecurity', 'Innovation']
            }
        ]
        
        for project_data in projects_data:
            project = Project(
                title=project_data['title'],
                description=project_data['description'],
                year=project_data['year'],
                status=project_data['status']
            )
            project.interests = [interests[i] for i in project_data['interests']]
            db.session.add(project)
        
        db.session.commit()
        print(f"   ✓ Created {len(projects_data)} projects")
        
        print("\n" + "="*60)
        print("✓ Database initialized successfully!")
        print("="*60)
        print(f"\nDatabase Statistics:")
        print(f"  • {Interest.query.count()} interests")
        print(f"  • {Event.query.count()} events")
        print(f"  • {Document.query.count()} documents")
        print(f"  • {Contact.query.count()} contacts")
        print(f"  • {Project.query.count()} projects")
        print("\nYou can now run: python app.py")
        print("="*60)

if __name__ == '__main__':
    init_database()
