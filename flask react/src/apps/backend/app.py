from flask import Flask, request, jsonify

from flask_cors import CORS
from models import db, Task, Comment

app = Flask(__name__)
CORS(app)

# Database config
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Init DB
db.init_app(app)

# ------------------------
# TASK APIs (basic)
# ------------------------

@app.route("/api/tasks", methods=["POST", "GET"])
def tasks():
    print("✅ /api/tasks ROUTE HIT")

    if request.method == "POST":
        data = request.get_json()
        print("POST DATA:", data)
        task = Task(title=data["title"])
        db.session.add(task)
        db.session.commit()
        return jsonify({"id": task.id, "title": task.title}), 201

    tasks = Task.query.all()
    return jsonify([{"id": t.id, "title": t.title} for t in tasks])




# COMMENTS CRUD APIs

# CREATE comment
@app.route("/api/tasks/<int:task_id>/comments", methods=["POST"])
def add_comment(task_id):
    data = request.get_json()
    comment = Comment(
        content=data["content"],
        task_id=task_id
    )
    db.session.add(comment)
    db.session.commit()
    return jsonify({
        "id": comment.id,
        "content": comment.content
    }), 201


# READ comments for a task
@app.route("/api/tasks/<int:task_id>/comments", methods=["GET"])
def get_comments(task_id):
    comments = Comment.query.filter_by(task_id=task_id).all()
    return jsonify([
        {"id": c.id, "content": c.content}
        for c in comments
    ])

@app.route("/api/tasks/<int:task_id>", methods=["PUT", "DELETE"])
def update_delete_task(task_id):
    task = Task.query.get_or_404(task_id)

    if request.method == "PUT":
        data = request.get_json()
        task.title = data["title"]
        db.session.commit()
        return jsonify({
            "id": task.id,
            "title": task.title
        })

    if request.method == "DELETE":
        db.session.delete(task)
        db.session.commit()
        return jsonify({"message": "Task deleted"})

#
# ------------------------
# APP START (Flask 3 compatible)
# ------------------------

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
