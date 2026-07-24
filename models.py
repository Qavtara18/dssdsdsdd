from flask_login import UserMixin
from extensions import db


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    is_admin = db.Column(
        db.Boolean,
        default=False
    )


class Tour(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(
        db.String(100),
        nullable=False
    )

    country = db.Column(
        db.String(100),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    price = db.Column(
        db.Integer,
        nullable=False
    )

    image = db.Column(
        db.String(500)
    )

    summer_offer = db.Column(
        db.Boolean,
        default=False
    )
    show_on_home = db.Column(db.Boolean, default=False)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    tour_id = db.Column(
        db.Integer,
        db.ForeignKey("tour.id"),
        nullable=False
    )

    date = db.Column(
        db.Date,
        nullable=False
    )

    user = db.relationship(
        "User",
        backref="bookings"
    )

    tour = db.relationship(
        "Tour",
        backref="bookings"
    )


class Favorite(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    tour_id = db.Column(
        db.Integer,
        db.ForeignKey("tour.id"),
        nullable=False
    )

    user = db.relationship(
        "User",
        backref="favorites"
    )

    tour = db.relationship(
        "Tour",
        backref="favorites"
    )