from sqlalchemy.orm import Session

from app.models.user import User
from app.utils.security import hash_password


def create_user(db: Session, username, email, password):

    user = User(
        username=username,
        email=email,
        hashed_password=hash_password(password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user