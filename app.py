from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask backend is running"

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    email = request.form.get("email")

    print("Received Data:", name, email)

    return jsonify({
        "message": "Data received",
        "name": name,
        "email": email
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)