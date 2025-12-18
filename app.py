from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database config (SQLite)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Database model
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    complete = db.Column(db.Boolean, default=False)

# Home page
@app.route("/")
def index():
    todos = Todo.query.all()
    return render_template("index.html", todos=todos)

# Add todo
@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name")
    if name:
        new_todo = Todo(name=name)
        db.session.add(new_todo)
        db.session.commit()
    return redirect("/")

# Mark complete
@app.route("/update/<int:todo_id>")
def update(todo_id):
    todo = Todo.query.get(todo_id)
    if todo:
        todo.complete = True
        db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # creates database + tables
    app.run(debug=True)
