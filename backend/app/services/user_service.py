from app.models.user import User
from app.core.security import hash_password

def create_user(db, user):
    db_user = User(
        email=user.email,
        hashed_password=hash_password(user.password),
        role="user"
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def authenticate_user(db, email, password):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        return None

    from app.core.security import verify_password

    if not verify_password(password, user.hashed_password):
        return None

    return user