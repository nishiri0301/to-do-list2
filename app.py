from flask import Flask, render_template, request, redirect
import json
import os
from datetime import datetime

app = Flask(__name__)

FILE_NAME = "todos.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as f:
        todos = json.load(f)
else:
    todos = []

def save_todos():
    with open(FILE_NAME, "w") as f:
        json.dump(todos, f)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        todo = request.form.get("todo")
        if todo:
            now = datetime.now()
            date_str = now.strftime("%Y-%m-%d (%a)")

            todos.append({
                "text": todo,
                "done": False,
                "date": date_str
            })
            save_todos()
        return redirect("/")

    return render_template("index.html", todos=todos)

@app.route("/complete/<int:index>")
def complete(index):
    todos[index]["done"] = not todos[index]["done"]
    save_todos()
    return redirect("/")

@app.route("/delete/<int:index>")
def delete(index):
    todos.pop(index)
    save_todos()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
