"""
Tests for recommendation algorithm
"""
import pytest
from models import Student, Interest, Event
from datetime import datetime, timedelta


def test_recommendation_algorithm(app, db):
    """Test the core recommendation matching logic"""
    # Create interests
    ai = Interest(name='AI', description='AI')
    business = Interest(name='Business', description='Business')
    db.session.add_all([ai, business])
    db.session.commit()
    
    # Create student with AI interest only
    student = Student(email='ai.student@test.de')
    student.set_password('pass')
    student.interests = [ai]
    db.session.add(student)
    
    # Create events with different interests
    ai_event = Event(
        title='AI Event',
        description='AI workshop',
        event_date=datetime.now() + timedelta(days=1)
    )
    ai_event.interests = [ai]
    
    business_event = Event(
        title='Business Event',
        description='Business workshop',
        event_date=datetime.now() + timedelta(days=1)
    )
    business_event.interests = [business]
    
    db.session.add_all([ai_event, business_event])
    db.session.commit()
    
    # Get student's interest IDs
    interest_ids = [i.id for i in student.interests]
    
    # Query matching events (this is the recommendation logic)
    matching_events = Event.query.join(Event.interests).filter(
        Interest.id.in_(interest_ids)
    ).distinct().all()
    
    # Should only match AI event
    assert len(matching_events) == 1
    assert matching_events[0].title == 'AI Event'
    
    # Business event should NOT be in results
    assert not any(e.title == 'Business Event' for e in matching_events)


def test_recommendation_with_multiple_interests(app, db):
    """Test recommendations with multiple student interests"""
    # Create interests
    ai = Interest(name='AI2', description='AI')
    software = Interest(name='Software2', description='Software')
    business = Interest(name='Business2', description='Business')
    db.session.add_all([ai, software, business])
    db.session.commit()
    
    # Create student with AI and Software interests
    student = Student(email='multi.student@test.de')
    student.set_password('pass')
    student.interests = [ai, software]
    db.session.add(student)
    
    # Create events
    ai_event = Event(title='AI Event 2', description='AI')
    ai_event.interests = [ai]
    
    software_event = Event(title='Software Event 2', description='Software')
    software_event.interests = [software]
    
    business_event = Event(title='Business Event 2', description='Business')
    business_event.interests = [business]
    
    db.session.add_all([ai_event, software_event, business_event])
    db.session.commit()
    
    # Get recommendations
    interest_ids = [i.id for i in student.interests]
    matching_events = Event.query.join(Event.interests).filter(
        Interest.id.in_(interest_ids)
    ).distinct().all()
    
    # Should match AI and Software events, but not Business
    assert len(matching_events) == 2
    titles = [e.title for e in matching_events]
    assert 'AI Event 2' in titles
    assert 'Software Event 2' in titles
    assert 'Business Event 2' not in titles
