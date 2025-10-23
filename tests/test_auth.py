import os
import tempfile
import pytest

from app import app, db
from models import User, Book


@pytest.fixture
def client(tmp_path, monkeypatch):
    # use a temporary sqlite DB for tests to avoid requiring MySQL
    db_fd = tmp_path / 'test.db'
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_fd}'
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            # create a sample book
            book = Book(title='Test Book', author='Author', description='Desc', price=1.99)
            db.session.add(book)
            db.session.commit()
        yield client


def test_register_and_login(client):
    # register
    rv = client.post('/register', data={'email': 'test@example.com', 'password': 'secret'}, follow_redirects=True)
    assert b'Registered' in rv.data or b'Please log in' in rv.data

    # login
    rv = client.post('/login', data={'email': 'test@example.com', 'password': 'secret'}, follow_redirects=True)
    assert b'Logged in' in rv.data
