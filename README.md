# Accounting-Web v1.0

A multi-user web-based accounting ledger application built with Flask.

## Features

- **User Authentication**: Secure registration and login system
- **Transaction Management**: Add, view, and categorize income/expenses
- **Budget Tracking**: Set and monitor spending budgets by category
- **Financial Reports**: JSON API for financial summaries
- **Multi-user Support**: Complete data isolation between users
- **Responsive UI**: Modern Bootstrap 5 interface

## Tech Stack

- **Backend**: Python 3.11, Flask 2.3, SQLAlchemy 2.x
- **Authentication**: Flask-Login, Flask-WTF
- **Database**: SQLite (development), with migration support
- **Frontend**: Bootstrap 5 CDN, Jinja2 templates
- **Testing**: pytest with 100% coverage requirement
- **Code Quality**: ruff (linting), mypy (type checking)

## Quick Start

### Prerequisites

- Python 3.11
- pip

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd accounting_web
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
flask init-db
```

5. Run the application:
```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`

## Usage

### Registration and Login

1. Navigate to the application
2. Click "Register" to create a new account
3. Use "Login" to access your account

### Managing Transactions

1. After logging in, you'll see the ledger page
2. Use the "Add Transaction" form to record income/expenses
3. Select category, amount, and add optional notes
4. Mark transactions as income or expense

### Budget Management

1. Click "Budget Management" to set spending limits
2. Set monthly budgets for different categories
3. View progress bars showing spending vs. budget
4. Monitor remaining budget amounts

### Financial Reports

- Access JSON reports at `/ledger/report`
- View total income, expenses, and net amounts
- See spending breakdown by category

## API Endpoints

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout

### Ledger
- `GET /ledger/` - View transaction ledger
- `POST /ledger/txn/add` - Add new transaction
- `GET /ledger/report` - Get financial report (JSON)
- `GET /ledger/budget` - View budget management
- `POST /ledger/budget/set` - Set/update budget

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-fail-under=100

# Run specific test file
pytest tests/test_auth.py
```

### Code Quality

```bash
# Lint code
ruff check .

# Type checking
mypy .

# Format code
ruff format .
```

### Database Migrations

```bash
# Create migration
flask db migrate -m "Description"

# Apply migration
flask db upgrade
```

## Configuration

Environment variables (set in `.flask_env`):

- `FLASK_APP=run.py`
- `FLASK_ENV=development`
- `SECRET_KEY=dev-only-change-me`
- `SQLALCHEMY_DATABASE_URI=sqlite:///accounting_web.db`

## Performance

The application is optimized for performance:
- Report generation handles 100k+ transactions in <300ms
- Efficient database queries with proper indexing
- User data isolation for security

## Security Features

- CSRF protection on all forms
- Password hashing with Werkzeug
- User session management
- Complete data isolation between users
- SQL injection protection via SQLAlchemy ORM

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Ensure all tests pass: `pytest --cov=. --cov-fail-under=100`
5. Run code quality checks: `ruff check . && mypy .`
6. Submit a pull request

## License

This project is licensed under the MIT License.
