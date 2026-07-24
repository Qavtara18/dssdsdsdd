from flask_wtf import FlaskForm
from wtforms import BooleanField
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    IntegerField,
    TextAreaField,
    DateField
)


from wtforms.validators import (
    DataRequired,
    Length,
    Email
)


class RegisterForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[DataRequired()]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=4)
        ]
    )

    submit = SubmitField("Register")


class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[DataRequired()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    submit = SubmitField("Login")


class TourForm(FlaskForm):

    title = StringField(
        "Tour Name",
        validators=[DataRequired()]
    )

    image = StringField(
        "Image URL",
        validators=[DataRequired()]
    )

    country = StringField(
        "Country",
        validators=[DataRequired()]
    )

    price = IntegerField(
        "Price",
        validators=[DataRequired()]
    )

    description = TextAreaField(
        "Description",
        validators=[
            DataRequired(),
            Length(min=10)
        ]
    )
    show_on_home = BooleanField("მთავარ გვერდზე გამოჩნდეს")

    submit = SubmitField("Add Tour")
    summer_offer = BooleanField("ზაფხულის შეთავაზება")

class BookingForm(FlaskForm):
    date = DateField("თარიღი", format="%Y-%m-%d")

    submit = SubmitField("დაჯავშნა")

class AdminRegisterForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[DataRequired()]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=4)
        ]
    )

    admin_code = PasswordField(
        "Admin Code",
        validators=[DataRequired()]
    )

    submit = SubmitField("Create Admin")