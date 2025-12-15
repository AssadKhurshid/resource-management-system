"""
Pytest configuration and shared fixtures
This ensures proper database isolation between tests
"""
import pytest
from app import app as flask_app
from models import db as _db


@pytest.fixture(scope='function')
def app():
    """Create application for testing"""
    flask_app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'SECRET_KEY': 'test-secret-key',
        'WTF_CSRF_ENABLED': False,
    })
    
    # Create application context
    ctx = flask_app.app_context()
    ctx.push()
    
    yield flask_app
    
    ctx.pop()


@pytest.fixture(scope='function')
def db(app):
    """Create database for testing"""
    _db.create_all()
    
    yield _db
    
    _db.session.remove()
    _db.drop_all()


@pytest.fixture(scope='function')
def client(app, db):
    """Create test client"""
    return app.test_client()