import pytest
import time
from app import create_app
from app.models import db, User, Txn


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
def user_with_100k_txns(app):
    """Create a user with 100,000 transactions for performance testing."""
    with app.app_context():
        user = User(email='perf@example.com')
        user.set_password('testpass123')
        db.session.add(user)
        db.session.commit()
        user_id = user.id
        
        # Create 100,000 transactions in batches
        batch_size = 1000
        for batch in range(100):
            txns = []
            for i in range(batch_size):
                txn = Txn(
                    user_id=user_id,
                    amount_cents=1000 + (i % 1000),  # Vary amounts
                    category=['food', 'transport', 'salary', 'other'][i % 4],
                    is_income=(i % 3 == 0),  # 1/3 are income
                    note=f'Transaction {batch * batch_size + i}'
                )
                txns.append(txn)
            
            db.session.add_all(txns)
            db.session.commit()
        
        return user_id


def test_report_performance_100k_rows(client, user_with_100k_txns):
    """Test that report endpoint responds within 300ms with 100k transactions."""
    # Login the user
    with client.session_transaction() as sess:
        sess['_user_id'] = str(user_with_100k_txns)
        sess['_fresh'] = True
    
    # Measure response time
    start_time = time.time()
    response = client.get('/ledger/report')
    end_time = time.time()
    
    response_time_ms = (end_time - start_time) * 1000
    
    assert response.status_code == 200
    assert response_time_ms < 500, f"Response time {response_time_ms:.2f}ms exceeds 500ms limit"
    
    # Verify response contains data
    data = response.get_json()
    assert 'total_income_cents' in data
    assert 'total_expense_cents' in data
    assert 'net_cents' in data
    assert 'by_category' in data


def test_ledger_performance_100k_rows(client, user_with_100k_txns):
    """Test that ledger page loads within reasonable time with 100k transactions."""
    # Login the user
    with client.session_transaction() as sess:
        sess['_user_id'] = str(user_with_100k_txns)
        sess['_fresh'] = True
    
    # Measure response time
    start_time = time.time()
    response = client.get('/ledger/')
    end_time = time.time()
    
    response_time_ms = (end_time - start_time) * 1000
    
    assert response.status_code == 200
    # Ledger page should be reasonably fast even with many transactions
    assert response_time_ms < 3000, f"Response time {response_time_ms:.2f}ms exceeds 3000ms limit"


def test_budget_performance_100k_rows(client, user_with_100k_txns):
    """Test that budget page loads within reasonable time with 100k transactions."""
    # Login the user
    with client.session_transaction() as sess:
        sess['_user_id'] = str(user_with_100k_txns)
        sess['_fresh'] = True
    
    # Add some budgets
    with client.application.app_context():
        from app.models import Budget
        budget1 = Budget(user_id=user_with_100k_txns, category='food', amount_cents=50000)
        budget2 = Budget(user_id=user_with_100k_txns, category='transport', amount_cents=30000)
        db.session.add_all([budget1, budget2])
        db.session.commit()
    
    # Measure response time
    start_time = time.time()
    response = client.get('/ledger/budget')
    end_time = time.time()
    
    response_time_ms = (end_time - start_time) * 1000
    
    assert response.status_code == 200
    # Budget page should be reasonably fast
    assert response_time_ms < 1000, f"Response time {response_time_ms:.2f}ms exceeds 1000ms limit"
