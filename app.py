from flask import Flask, render_template, request, redirect
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from database.db import get_user, create_ticket, get_tickets, update_status

app = Flask(__name__)
app.secret_key = "secret123"

login_manager = LoginManager()
login_manager.init_app(app)

class User(UserMixin):
    def __init__(self, id, role):
        self.id = id
        self.role = role

@login_manager.user_loader
def load_user(user_id):
    return User(user_id, "user")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = get_user(username, password)

        if user:
            login_user(User(user[0], user[3]))
            return redirect("/dashboard")

    return render_template("login.html")

@app.route("/dashboard")
@login_required
def dashboard():
    tickets = get_tickets()
    return render_template("dashboard.html", tickets=tickets, role=current_user.role)

@app.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        title = request.form["title"]
        category = request.form["category"]
        priority = request.form["priority"]

        create_ticket(title, category, priority)
        return redirect("/dashboard")

    return render_template("create_ticket.html")

@app.route("/update/<int:id>/<status>")
@login_required
def update(id, status):
    if current_user.role == "admin":
        update_status(id, status)
    return redirect("/dashboard")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)