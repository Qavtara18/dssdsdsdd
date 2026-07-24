from flask import render_template, redirect, url_for, flash
from datetime import date, timedelta
from flask import request
from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


from app import app
from extensions import db, login_manager
from models import User, Tour, Booking, Favorite
from forms import (
    RegisterForm,
    LoginForm,
    TourForm,
    BookingForm,
    AdminRegisterForm
)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


@app.route("/")
def home():

    home_tours = Tour.query.filter_by(show_on_home=True).all()

    return render_template(
        "index.html",
        tours=home_tours
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/tours")
def tours():

    sort = request.args.get("sort")

    if sort == "low":

        normal_tours = Tour.query.filter_by(
            summer_offer=False
        ).order_by(Tour.price.asc()).all()

    elif sort == "high":

        normal_tours = Tour.query.filter_by(
            summer_offer=False
        ).order_by(Tour.price.desc()).all()

    else:

        normal_tours = Tour.query.filter_by(
            summer_offer=False
        ).all()

    summer_tours = Tour.query.filter_by(
        summer_offer=True
    ).all()

    return render_template(
        "tours.html",
        tours=normal_tours,
        summer_tours=summer_tours
    )


@app.route("/register", methods=["GET", "POST"])
def register():

    form = RegisterForm()

    if form.validate_on_submit():

        existing_username = User.query.filter_by(
            username=form.username.data
        ).first()

        if existing_username:
            flash("❌ ეს მომხმარებლის სახელი უკვე გამოყენებულია. აირჩიეთ სხვა.")
            return render_template("register.html", form=form)

        existing_email = User.query.filter_by(
            email=form.email.data
        ).first()

        if existing_email:
            flash("❌ ეს ელფოსტა უკვე რეგისტრირებულია.")
            return render_template("register.html", form=form)

        user_password = generate_password_hash(form.password.data)

        new_user = User()
        new_user.username = form.username.data
        new_user.email = form.email.data
        new_user.password = user_password

        db.session.add(new_user)
        db.session.commit()

        flash("✅ რეგისტრაცია წარმატებით დასრულდა!")
        return redirect(url_for("login"))

    return render_template("register.html", form=form)

@app.route("/admin-register", methods=["GET", "POST"])
def admin_register():

    form = AdminRegisterForm()

    if form.validate_on_submit():

        if form.admin_code.data != "TravelQavtara":

            flash("ადმინისტრატორის კოდი არასწორია!")

            return redirect(url_for("admin_register"))

        admin = User()

        admin.username = form.username.data
        admin.email = form.email.data
        admin.password = generate_password_hash(
            form.password.data
        )
        admin.is_admin = True

        db.session.add(admin)
        db.session.commit()

        flash("ადმინისტრატორი წარმატებით შეიქმნა!")

        return redirect(url_for("login"))

    return render_template(
        "admin_register.html",
        form=form
    )

@app.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(
            email=form.email.data
        ).first()

        if user and check_password_hash(
                user.password,
                form.password.data):

            login_user(user)

            return redirect(
                url_for("home")
            )

        flash("Incorrect email or password")

    return render_template(
        "login.html",
        form=form
    )

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("home"))


@app.route("/book/<int:tour_id>", methods=["GET", "POST"])
@login_required
def book_tour(tour_id):

    form = BookingForm()

    tour = db.session.get(Tour, tour_id)

    today = date.today()

    max_date = today + timedelta(days=365)

    if form.validate_on_submit():

        booking = Booking(
            user_id=current_user.id,
            tour_id=tour_id,
            date=form.date.data
        )

        db.session.add(booking)
        db.session.commit()

        flash("🎉 გილოცავთ! თქვენ წარმატებით დაჯავშნეთ მოგზაურობა!")

        return redirect(url_for("home"))

    return render_template(
        "book_tour.html",
        form=form,
        tour=tour,
        today=today,
        max_date=max_date
    )


@app.route("/bookings")
@login_required
def bookings():

    user_bookings = Booking.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "bookings.html",
        bookings=user_bookings
    )


@app.route("/footer")
def footer():
    return render_template("footer.html")

@app.route("/admin")
@login_required
def admin():

    if not current_user.is_admin:
        return redirect(url_for("home"))

    tours_list = Tour.query.all()

    return render_template(
        "admin.html",
        tours=tours_list
    )


@app.route("/add-tour", methods=["GET", "POST"])
@login_required
def add_tour():

    if not current_user.is_admin:
        return redirect(url_for("home"))

    form = TourForm()

    if form.validate_on_submit():

        new_tour = Tour(
            title=form.title.data,
            country=form.country.data,
            description=form.description.data,
            price=form.price.data,
            image=form.image.data,
            summer_offer=form.summer_offer.data,
            show_on_home=form.show_on_home.data
        )

        db.session.add(new_tour)
        db.session.commit()

        flash("Tour added successfully")

        return redirect(url_for("admin"))

    return render_template(
        "add_tour.html",
        form=form
             )

@app.route("/delete/<int:tour_id>")
@login_required
def delete_tour(tour_id):

    if not current_user.is_admin:
        return redirect(url_for("home"))

    tour = Tour.query.get_or_404(tour_id)

    Booking.query.filter_by(tour_id=tour.id).delete()
    Favorite.query.filter_by(tour_id=tour.id).delete()

    db.session.delete(tour)
    db.session.commit()

    flash("✅ ტური წარმატებით წაიშალა!")

    return redirect(url_for("admin"))

@app.route("/favorite/<int:tour_id>")
@login_required
def favorite_tour(tour_id):

    favorite = Favorite.query.filter_by(
        user_id=current_user.id,
        tour_id=tour_id
    ).first()

    if favorite is None:

        favorite = Favorite(
            user_id=current_user.id,
            tour_id=tour_id
        )

        db.session.add(favorite)
        db.session.commit()

        flash("❤️ ტური დაემატა ფავორიტებში!")

    else:

        flash("ეს ტური უკვე ფავორიტებშია!")

    return redirect(url_for("tours"))


@app.route("/favorites")
@login_required
def favorites():

    favorites = Favorite.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "favorites.html",
        favorites=favorites
    )


@app.route("/remove-favorite/<int:favorite_id>")
@login_required
def remove_favorite(favorite_id):

    favorite = db.session.get(Favorite, favorite_id)

    if favorite and favorite.user_id == current_user.id:

        db.session.delete(favorite)
        db.session.commit()

        flash("❤️ ტური წაიშალა ფავორიტებიდან!")

    return redirect(url_for("favorites"))

@app.route("/success")
@login_required
def book_tour_success():
    return render_template("success.html")

@app.route("/delete-booking/<int:booking_id>")
@login_required
def delete_booking(booking_id):

    booking = db.session.get(Booking, booking_id)

    if booking and booking.user_id == current_user.id:
        db.session.delete(booking)
        db.session.commit()

        flash("❌ ჯავშანი წარმატებით გაუქმდა!")

    return redirect(url_for("bookings"))

