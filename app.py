
from flask import Flask, render_template, redirect, url_for, session

from config import Config
from routes.auth import auth_bp
from routes.student import student_bp
from routes.auth import login_required

from models.student import count_students

app = Flask(__name__)

app.config.from_object(Config)

app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/dashboard")
@login_required
def dashboard():

    total_students = count_students()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        username=session.get("username")
    )


if __name__ == "__main__":
    app.run(debug=True)
