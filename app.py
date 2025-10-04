from flask import Flask, flash, render_template, redirect, request, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import os

from models import db, User, Coin

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///coins.db'

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ==== Routes ====

@app.route('/')
def index():
    coins = Coin.query.filter_by(public=True).all()
    return render_template('index.html', coins=coins)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = generate_password_hash(password, method='sha256')
        new_user = User(Username=username, Password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return redirect(url_for('index'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(Username=username).first()
        if user and check_password_hash(user.Password, password):
            login_user(user)
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route("/profile")
@login_required
def profile():
    return render_template("profile.html", user=current_user)

@app.route('/coin_form', methods=['GET', 'POST'])
@login_required
def add_coin():
    if request.method == 'POST':
        name = request.form['name']
        country = request.form['country']
        year = request.form['year']
        description = request.form['description']
        image = request.form['image']
        public = 'public' in request.form
        new_coin = Coin(Name=name, Country=country, Year=year, Description=description, Image=image, public=public, owner=current_user)
        db.session.add(new_coin)
        db.session.commit()
        return redirect(url_for('profile'))
    return render_template('coin_form.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)