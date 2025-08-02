from flask_sqlalchemy import SQLAlchemy
from flask import Flask
from datetime import datetime

#Inizializing app
app = Flask(__name__)
app.secret_key = "hello"

#Database configuration and intializing
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

#Users data base model
class Users_mod(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(20), nullable = False)
    email = db.Column(db.String(50), nullable = False, unique = True)
    password = db.Column(db.String(50), nullable = False)

#food database : 
class FoodItem(db.Model): 
    id = db.Column(db.Integer, primary_key = True)
    posted_by = db.Column(db.String(50), nullable=False)
    title = db.Column(db.String(20), nullable = False)
    description = db.Column(db.Text, nullable = False)
    quantity = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    expiry_date = db.Column(db.DateTime, nullable = False)
    contact = db.Column(db.String(100), nullable=False)
    posted_at = db.Column(db.DateTime, default = datetime.utcnow) 

    def __repr__(self):
        return f"<FoodItem {self.title}>"

