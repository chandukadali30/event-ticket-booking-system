from getpass import getpass

from app.database import SessionLocal
from app.models import User
from app.services.auth import hash_password


def create_admin():
    db = SessionLocal()

    try:
        name = input("Admin name: ")
        email = input("Admin email: ").strip().lower()
        password = getpass("Admin password: ")

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("This email is already registered.")
            return

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return

        admin = User(
            name=name,
            email=email,
            hashed_password=hash_password(password),
            is_admin=True,
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully!")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()