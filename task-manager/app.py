from flask import Flask, request, jsonify
from flask_login import LoginManager, login_required, current_user
from models import db, User, Task
from auth import register_user, authenticate

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SECRET_KEY"] = "dev-secret"

db.init_app(app)
login_manager = LoginManager(app)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route("/register", methods=["POST"])
def register():
    data = request.json
    user = register_user(data["username"], data["email"], data["password"])
    return jsonify({"id": user.id, "username": user.username}), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    user = authenticate(data["username"], data["password"])
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401
    return jsonify({"id": user.id, "username": user.username})


@app.route("/tasks", methods=["GET"])
@login_required
def list_tasks():
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    return jsonify([
        {"id": t.id, "title": t.title, "done": t.done, "priority": t.priority}
        for t in tasks
    ])


@app.route("/tasks", methods=["POST"])
@login_required
def create_task():
    data = request.json
    task = Task(
        title=data["title"],
        description=data.get("description"),
        priority=data.get("priority", "medium"),
        user_id=current_user.id,
    )
    db.session.add(task)
    db.session.commit()
    return jsonify({"id": task.id, "title": task.title}), 201


@app.route("/tasks/<int:task_id>", methods=["PATCH"])
@login_required
def update_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"error": "Not found"}), 404
    data = request.json
    if "done" in data:
        task.done = data["done"]
    if "priority" in data:
        task.priority = data["priority"]
    db.session.commit()
    return jsonify({"id": task.id, "done": task.done})


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
@login_required
def delete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"error": "Not found"}), 404
    db.session.delete(task)
    db.session.commit()
    return "", 204


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
