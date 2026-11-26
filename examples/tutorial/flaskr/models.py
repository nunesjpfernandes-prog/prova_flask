from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    avatar = db.Column(
        db.String(255),
        nullable=True
    )


class Post(db.Model):
    __tablename__ = "post"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    author_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    created = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    body = db.Column(
        db.Text,
        nullable=False
    )

    imagem_post = db.Column(
        db.String(255),
        nullable=True
    )
    author = db.relationship(
        "User",
        backref="posts"
    )