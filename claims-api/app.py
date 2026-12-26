from flask import Flask,jsonify

app=Flask(__name__)

claims=[
    {"id": 1, "customer": "Nimal", "type": "motor", "status": "open"},
    {"id": 2, "customer": "Kamala", "type": "health", "status": "paid"},
]

@app.route("/claims")

def list_claims():
    return jsonify(claims)

app.run(port=5002)