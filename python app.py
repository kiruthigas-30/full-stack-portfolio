from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

projects = []

@app.route("/projects", methods=["POST"])
def add_project():
    data = request.get_json()

    new_project = {
        "id": len(projects) + 1,
        "title": data.get("title"),
        "desc": data.get("desc"),
        "link": data.get("link")
    }

    projects.append(new_project)

    return jsonify({
        "message": "Project added successfully!",
        "project": new_project
    })
print(projects)
@app.route("/projects", methods=["GET"])
def get_projects():
    return jsonify(projects)
@app.route("/")
def home():
    return "Backend is working!"

if __name__ == "__main__":
    app.run(debug=True)
