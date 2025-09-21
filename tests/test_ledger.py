import pytest
import json
from datetime import datetime
from flask import url_for
from app import create_app
from app.models import db, User, Txn, Budget


@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def user(app):
    with app.app_context():
        user = User(email='test@example.com')
        user.set_password('testpass123')
        db.session.add(user)
        db.session.commit()
        user_id = user.id  # Get the ID before the session closes
        db.session.close()
        return user_id


@pytest.fixture
def logged_in_client(client, user):
    """Client with logged in user."""
    with client.session_transaction() as sess:
        # Simulate login by setting session
        sess['_user_id'] = str(user)
        sess['_fresh'] = True
    
    return client


def test_add_txn(logged_in_client, user):
    """Test adding a transaction."""
    response = logged_in_client.post('/ledger/txn/add', data={
        'amount': '25.50',
        'category': 'food',
        'note': 'Lunch',
        'is_income': 'false'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b'Transaction added successfully!' in response.data
    
    # Verify transaction was saved
    with logged_in_client.application.app_context():
        txn = Txn.query.filter_by(user_id=user).first()
        assert txn is not None
        assert txn.amount_cents == 2550
        assert txn.category == 'food'
        assert txn.note == 'Lunch'
        assert txn.is_income == False


def test_report_json_schema(logged_in_client, user):
    """Test report endpoint returns correct JSON schema."""
    # Add some test transactions
    with logged_in_client.application.app_context():
        txn1 = Txn(user_id=user, amount_cents=10000, category='salary', is_income=True)
        txn2 = Txn(user_id=user, amount_cents=2500, category='food', is_income=False)
        txn3 = Txn(user_id=user, amount_cents=1500, category='transport', is_income=False)
        db.session.add_all([txn1, txn2, txn3])
        db.session.commit()
    
    response = logged_in_client.get('/ledger/report')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    
    # Check required fields
    assert 'total_income_cents' in data
    assert 'total_expense_cents' in data
    assert 'net_cents' in data
    assert 'by_category' in data
    
    # Check values
    assert data['total_income_cents'] == 10000
    assert data['total_expense_cents'] == 4000
    assert data['net_cents'] == 6000
    assert data['by_category']['food'] == 2500
    assert data['by_category']['transport'] == 1500


def test_budget_upsert(logged_in_client, user):
    """Test budget creation and update."""
    # Create budget
    response = logged_in_client.post('/ledger/budget/set', data={
        'category': 'food',
        'amount': '500.00'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b'Budget set successfully!' in response.data
    
    # Verify budget was created
    with logged_in_client.application.app_context():
        budget = Budget.query.filter_by(user_id=user, category='food').first()
        assert budget is not None
        assert budget.amount_cents == 50000
    
    # Update budget
    response = logged_in_client.post('/ledger/budget/set', data={
        'category': 'food',
        'amount': '600.00'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    
    # Verify budget was updated
    with logged_in_client.application.app_context():
        budget = Budget.query.filter_by(user_id=user, category='food').first()
        assert budget.amount_cents == 60000


def test_user_isolation(logged_in_client, app):
    """Test that users cannot see each other's data."""
    # Create another user
    with app.app_context():
        user2 = User(email='test2@example.com')
        user2.set_password('testpass123')
        db.session.add(user2)
        db.session.commit()
        user2_id = user2.id
        
        # Add transaction for user2
        txn = Txn(user_id=user2_id, amount_cents=1000, category='food', is_income=False)
        db.session.add(txn)
        db.session.commit()
    
    # User1 should not see user2's transaction
    response = logged_in_client.get('/ledger/')
    assert response.status_code == 200
    assert b'1000' not in response.data  # User2's transaction amount
    
    # User1's report should not include user2's data
    response = logged_in_client.get('/ledger/report')
    data = json.loads(response.data)
    assert data['total_expense_cents'] == 0  # User1 has no transactions


def test_ledger_month_filter(logged_in_client, user):
    """Test ledger filtering by month."""
    with logged_in_client.application.app_context():
        # Add transaction for current month
        txn1 = Txn(user_id=user, amount_cents=1000, category='food', is_income=False)
        db.session.add(txn1)
        db.session.commit()
    
    # Test current month
    response = logged_in_client.get('/ledger/')
    assert response.status_code == 200
    # Just verify the page loads correctly
    assert b'Transaction Ledger' in response.data
    
    # Test different month (should be empty)
    response = logged_in_client.get('/ledger/?month=2023-01')
    assert response.status_code == 200
    assert b'Transaction Ledger' in response.data
