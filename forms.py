from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, DateField, IntegerField, SelectField, DateTimeField, FileField
from wtforms.validators import DataRequired, Email
from datetime import datetime

class Login(FlaskForm):
    email = StringField("enter your email: ", validators = [DataRequired()], render_kw = {"placeholder":"example@gmail.com"})
    password = PasswordField("enter your password: ", validators = [DataRequired()], render_kw = {"placeholder":"enter your password"})
    submit = SubmitField("login")

class Signup(FlaskForm):
    email = StringField("enter your email: ", validators = [DataRequired()], render_kw = {"placeholder":"example@gmail.com"})
    name = StringField("enter your name: ", validators = [DataRequired()], render_kw = {"placeholder":"enter your name"})
    password = PasswordField("enter your password: ", validators = [DataRequired()], render_kw = {"placeholder":"enter your password"})
    submit = SubmitField("login")

#wilayas list
WILAYAS = [
    ('Adrar', 'Adrar'),
    ('Chlef', 'Chlef'),
    ('Laghouat', 'Laghouat'),
    ('Oum El Bouaghi', 'Oum El Bouaghi'),
    ('Batna', 'Batna'),
    ('Béjaïa', 'Béjaïa'),
    ('Biskra', 'Biskra'),
    ('Béchar', 'Béchar'),
    ('Blida', 'Blida'),
    ('Bouira', 'Bouira'),
    ('Tamanrasset', 'Tamanrasset'),
    ('Tébessa', 'Tébessa'),
    ('Tlemcen', 'Tlemcen'),
    ('Tiaret', 'Tiaret'),
    ('Tizi Ouzou', 'Tizi Ouzou'),
    ('Algiers', 'Algiers'),
    ('Djelfa', 'Djelfa'),
    ('Jijel', 'Jijel'),
    ('Sétif', 'Sétif'),
    ('Saïda', 'Saïda'),
    ('Skikda', 'Skikda'),
    ('Sidi Bel Abbès', 'Sidi Bel Abbès'),
    ('Annaba', 'Annaba'),
    ('Guelma', 'Guelma'),
    ('Constantine', 'Constantine'),
    ('Médéa', 'Médéa'),
    ('Mostaganem', 'Mostaganem'),
    ('MSila', 'MSila'),
    ('Mascara', 'Mascara'),
    ('Ouargla', 'Ouargla'),
    ('Oran', 'Oran'),
    ('El Bayadh', 'El Bayadh'),
    ('Illizi', 'Illizi'),
    ('Bordj Bou Arreridj', 'Bordj Bou Arreridj'),
    ('Boumerdès', 'Boumerdès'),
    ('El Tarf', 'El Tarf'),
    ('Tindouf', 'Tindouf'),
    ('Tissemsilt', 'Tissemsilt'),
    ('El Oued', 'El Oued'),
    ('Khenchela', 'Khenchela'),
    ('Souk Ahras', 'Souk Ahras'),
    ('Tipaza', 'Tipaza'),
    ('Mila', 'Mila'),
    ('Aïn Defla', 'Aïn Defla'),
    ('Naâma', 'Naâma'),
    ('Aïn Témouchent', 'Aïn Témouchent'),
    ('Ghardaïa', 'Ghardaïa'),
    ('Relizane', 'Relizane'),
    ('Timimoun', 'Timimoun'),
    ('Bordj Badji Mokhtar', 'Bordj Badji Mokhtar'),
    ('Ouled Djellal', 'Ouled Djellal'),
    ('Béni Abbès', 'Béni Abbès'),
    ('In Salah', 'In Salah'),
    ('In Guezzam', 'In Guezzam'),
    ('Touggourt', 'Touggourt'),
    ('Djanet', 'Djanet'),
    ('El MGhair', 'El MGhair'),
    ('El Menia', 'El Menia')
]


class Food_form(FlaskForm):
    title = StringField("food title:", validators = [DataRequired()])
    description = TextAreaField("describe the food", validators = [DataRequired()])
    quantity = StringField("quantity", validators = [DataRequired()])
    location = SelectField('Wilaya', choices=WILAYAS, validators=[DataRequired()])
    expiry_date = DateField("Expiration Date", validators=[DataRequired()])
    contact = StringField("Contact Info", validators=[DataRequired()])
    image = FileField("Optional Image")
    submit = SubmitField('Post Food')