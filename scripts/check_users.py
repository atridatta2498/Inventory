import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from werkzeug.security import check_password_hash
from app import app, db, User

def main():
    with app.app_context():
        users = User.query.all()
        print(f"Users count: {len(users)}")
        for u in users:
            print(u.id, u.email, u.role)
        admin = User.query.filter_by(email='admin@example.com').first()
        if admin:
            print('Admin exists, role=', admin.role)
            print('Password admin124 matches? ', check_password_hash(admin.password, 'admin124'))
        else:
            print('Admin not found')

if __name__ == '__main__':
    main()
