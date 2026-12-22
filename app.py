import os
from datetime import datetime, timezone

from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "PHISHGUARD_SECRET_KEY", "local-development-secret-change-this"
)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///phishguard.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

db = SQLAlchemy(app)
csrf = CSRFProtect(app)

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"]
)

# Local demo administrator.
# Change these environment variables before using the app.
ADMIN_USERNAME = os.environ.get("PHISHGUARD_ADMIN", "admin")
ADMIN_PASSWORD_HASH = os.environ.get(
    "PHISHGUARD_ADMIN_HASH",
    generate_password_hash("ChangeThisDemoPassword123!")
)


class Simulation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    clicks = db.Column(db.Integer, default=0)
    reports = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    simulation_id = db.Column(db.Integer, db.ForeignKey("simulation.id"))
    event_type = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


class QuizResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    participant_name = db.Column(db.String(100), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


def admin_required():
    return session.get("admin_logged_in") is True


@app.route("/")
def home():
    if admin_required():
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute", methods=["POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if username == ADMIN_USERNAME and check_password_hash(
            ADMIN_PASSWORD_HASH, password
        ):
            session.clear()
            session["admin_logged_in"] = True
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
def dashboard():
    if not admin_required():
        return redirect(url_for("login"))

    simulations = Simulation.query.order_by(Simulation.id.desc()).all()

    return render_template(
        "dashboard.html",
        simulations=simulations,
        total_simulations=Simulation.query.count(),
        total_clicks=db.session.query(
            db.func.sum(Simulation.clicks)
        ).scalar() or 0,
        total_reports=db.session.query(
            db.func.sum(Simulation.reports)
        ).scalar() or 0,
        total_quizzes=QuizResult.query.count()
    )


@app.route("/simulations")
def simulations():
    if not admin_required():
        return redirect(url_for("login"))

    return render_template(
        "simulation.html",
        simulations=Simulation.query.order_by(Simulation.id.desc()).all()
    )


@app.route("/simulation/create", methods=["POST"])
def create_simulation():
    if not admin_required():
        return redirect(url_for("login"))

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()

    if not title or not description or len(title) > 120:
        flash("Enter a valid title and description.")
        return redirect(url_for("simulations"))

    simulation = Simulation(title=title, description=description)
    db.session.add(simulation)
    db.session.commit()

    flash("Educational simulation created successfully.")
    return redirect(url_for("simulations"))


@app.route("/exercise/<int:simulation_id>")
def exercise(simulation_id):
    simulation = db.session.get(Simulation, simulation_id)
    if simulation is None:
        return "Exercise not found", 404

    return render_template("exercise.html", simulation=simulation)


@app.route("/exercise/<int:simulation_id>/click", methods=["POST"])
def mock_click(simulation_id):
    simulation = db.session.get(Simulation, simulation_id)
    if simulation is None:
        return "Exercise not found", 404

    simulation.clicks += 1
    db.session.add(Event(
        simulation_id=simulation_id,
        event_type="mock_link_clicked"
    ))
    db.session.commit()

    return redirect(url_for("training", simulation_id=simulation_id))


@app.route("/exercise/<int:simulation_id>/report", methods=["POST"])
def report_exercise(simulation_id):
    simulation = db.session.get(Simulation, simulation_id)
    if simulation is None:
        return "Exercise not found", 404

    simulation.reports += 1
    db.session.add(Event(
        simulation_id=simulation_id,
        event_type="simulation_reported"
    ))
    db.session.commit()

    return redirect(url_for("training", simulation_id=simulation_id))


@app.route("/training/<int:simulation_id>")
def training(simulation_id):
    simulation = db.session.get(Simulation, simulation_id)
    if simulation is None:
        return "Exercise not found", 404

    return render_template("training.html", simulation=simulation)


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    questions = [
        {
            "question": "An email asks you to urgently verify your password. What should you do?",
            "options": ["Click immediately", "Verify the sender and report it", "Reply with your password"],
            "answer": 1
        },
        {
            "question": "Which is a common phishing warning sign?",
            "options": ["Unexpected urgency", "A known contact", "A normal calendar reminder"],
            "answer": 0
        },
        {
            "question": "What should you do with a suspicious link?",
            "options": ["Open it", "Share it", "Avoid clicking and report it"],
            "answer": 2
        },
        {
            "question": "Why should you check a sender's email address?",
            "options": ["To identify impersonation", "To make email faster", "To increase storage"],
            "answer": 0
        },
        {
            "question": "What is multi-factor authentication?",
            "options": ["Using multiple passwords", "An additional identity verification step", "Sharing your password"],
            "answer": 1
        }
    ]

    if request.method == "POST":
        name = request.form.get("participant_name", "").strip()[:100]
        if not name:
            flash("Please enter your name.")
            return render_template("quiz.html", questions=questions)

        score = 0
        for index, question in enumerate(questions):
            if request.form.get(f"q{index}") == str(question["answer"]):
                score += 1

        result = QuizResult(participant_name=name, score=score)
        db.session.add(result)
        db.session.commit()

        return render_template(
            "quiz_result.html",
            score=score,
            total=len(questions),
            name=name
        )

    return render_template("quiz.html", questions=questions)


@app.route("/reports")
def reports():
    if not admin_required():
        return redirect(url_for("login"))

    results = QuizResult.query.order_by(
        QuizResult.id.desc()
    ).all()

    events = Event.query.order_by(Event.id.desc()).limit(100).all()

    return render_template(
        "reports.html",
        results=results,
        events=events
    )


@app.route("/health")
def health():
    return {"status": "PhishGuard running"}


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)