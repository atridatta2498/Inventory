import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import app, db, User
from werkzeug.security import generate_password_hash

DEFAULT_USERS = [
    {'name': 'Admin', 'email': 'admin@example.com', 'password': 'admin124', 'role': 'ADMIN'},
    {'name': 'Supervisor', 'email': 'supervisor@example.com', 'password': '123', 'role': 'SUPERVISOR'},
    {'name': 'Manager', 'email': 'manager@example.com', 'password': '123', 'role': 'MANAGER'},
    {'name': 'User', 'email': 'user@gmail.com', 'password': '123', 'role': 'USER'},
]

def main():
    created = 0
    with app.app_context():
        for u in DEFAULT_USERS:
            exists = User.query.filter_by(email=u['email']).first()
            if exists:
                continue
            user = User(
                name=u['name'],
                email=u['email'],
                password=generate_password_hash(u['password']),
                role=u['role']
            )
            db.session.add(user)
            created += 1
        db.session.commit()
    print(f"Seeded {created} users.")

if __name__ == '__main__':
    main()
