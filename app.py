#Imports
from flask import Flask, redirect, render_template, url_for, session, flash, request
from flask_sqlalchemy import SQLAlchemy
from forms import Login, Signup, Food_form
from app_db_init import Users_mod, db, app, FoodItem
from werkzeug.security import check_password_hash, generate_password_hash



#home page:
@app.route("/")
def index():
    return render_template("index.html")

#helper stuff

#Personnel page
@app.route("/PP")
def PP():
    if "id" in session :
        user = Users_mod.query.filter_by(id = session["id"]).first()
        ppf = FoodItem.query.filter_by(posted_by = user.name) #ppf stands for personnel posted food 
        return render_template("PP.html", ppf = ppf)
    else : 
        flash("you need to login first")
        return redirect(url_for("login"))

#post_edit
@app.route("/post_edit/<int:id>", methods = ["GET", "POST"])
def post_edit(id):
    form = Food_form()
    food = FoodItem.query.get_or_404(id)
    if form.validate_on_submit() :
        food.title = form.title.data
        food.description = form.description.data
        food.quantity = form.quantity.data
        food.location = form.location.data
        food.expiry_date = form.expiry_date.data
        food.contact = form.contact.data
        db.session.commit()
        flash("Post edited successfully.", "success")
        return redirect(url_for('PP'))

    return render_template("post_edit.html", form = form)


#delete
@app.route("/delete/<int:id>", methods=["GET", "POST"])
def delete(id):
    food = FoodItem.query.get_or_404(id)
    db.session.delete(food)
    db.session.commit()
    flash("Post deleted successfully.", "success")
    return redirect(url_for('PP'))


#add_food page 
@app.route("/add_food", methods = ["GET", "POST"])
def add_food():
    if "id" in session :
        form = Food_form()
        user = Users_mod.query.filter_by(id = session["id"]).first()
        if form.validate_on_submit():
            food = FoodItem(
                posted_by = user.name,
                title = form.title.data,
                description = form.description.data,
                quantity = form.quantity.data,
                location = form.location.data,
                expiry_date = form.expiry_date.data,
                contact = form.contact.data
            )
            db.session.add(food)
            db.session.commit()
            flash('food posted successfully')
            return redirect(url_for("food_posts"))
        else:
            print(form.errors)
            return render_template("add_food.html", form = form)
    else:
        flash("you need to login first")
        return redirect(url_for("login"))

#food_posts
@app.route("/food_posts", methods = ["GET", "POST"])
def food_posts():
    food = FoodItem.query.all()
    return render_template("food_posts.html", food = food  )




#login Page
@app.route("/login", methods = ["GET", "POST"])
def login():
    form = Login()
    if "id" in session:
        flash("you are already logedin")
        return redirect(url_for("add_food"))
    elif form.validate_on_submit():
        user = Users_mod.query.filter_by(email = form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            session["id"] = user.id
            flash("you logedin successfully")
            return redirect(url_for("add_food"))
        else:
            flash("wrong email or password")
            return redirect(url_for("login"))
    else:
        return render_template("login.html", form = form)


#logout  
@app.route("/logout")
def logout():
    session.pop("id")
    flash("you have been logged out")
    return redirect(url_for("index"))


#Signup page
@app.route("/signup", methods = ["GET", "POST"])
def signup():
    form = Signup()
    if form.validate_on_submit():
        user = Users_mod(
            name = form.name.data,
            email = form.email.data,
            password = generate_password_hash(form.password.data)
            )
        db.session.add(user)
        db.session.commit()
        flash("you have registered successfully")
        session["id"] = user.id
        return redirect(url_for("add_food"))
    return render_template("signup.html", form = form)


#Run the app and creating the db
if __name__ == "__main__" : 
    with app.app_context():
        db.create_all()
    app.run(debug = True)