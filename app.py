from flask import Flask,render_template, request, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from flask_mail import Mail, Message

app = Flask(__name__)
app.config["SECRET_KEY"] = "myflasksecretkey"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 465
app.config["MAIL_USE_SSL"] = True
app.config["MAIL_USERNAME"] = "saarttech@gmail.com"
app.config["MAIL_PASSWORD"] = "kjsjlyvtliournmi"
db = SQLAlchemy(app)

mail = Mail(app)

class FormDb(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80))
    last_name = db.Column(db.String(80))
    email = db.Column(db.String(80))
    date = db.Column(db.Date)
    occupation = db.Column(db.String(80))



@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        available_date = request.form["available_date"]
        date_obj = datetime.strptime(available_date, "%Y-%m-%d")
        occupation = request.form["occupation"]

        print(first_name,last_name,email, available_date,occupation)
        formdb = FormDb(first_name=first_name, last_name=last_name, email=email, date=date_obj, occupation=occupation)
        db.session.add(formdb)
        db.session.commit()
        message_body = f"{first_name} {last_name}, your form was submitted successfully."
        message = Message(subject="New Form Submitted", sender=app.config["MAIL_USERNAME"],
                          recipients=["saarttech@gmail.com"], body=message_body)
        mail.send(message)
        flash(f"{first_name}, your form was submitted successfully", "success")

    return render_template("index.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        app.run(debug=True, port=50001)