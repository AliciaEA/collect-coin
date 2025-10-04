from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()
class User(UserMixin, db.Model):
    IdUser = db.Column(db.Integer, primary_key=True)
    Username = db.Column(db.String(80), unique=True, nullable=False)
    Password = db.Column(db.String(200), nullable=False)
    Coins = db.relationship('Coin', backref='owner', lazy=True)
    
class Coin(db.Model):
    IdCoin = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100), nullable=False)
    Country = db.Column(db.String(100), nullable=False)
    Year = db.Column(db.Integer, nullable=False)
    Description = db.Column(db.Text, nullable=True)
    Image = db.Column(db.String(200), nullable=True)
    public = db.Column(db.Boolean, default=False)
    IdUser = db.Column(db.Integer, db.ForeignKey('user.IdUser'), nullable=False)