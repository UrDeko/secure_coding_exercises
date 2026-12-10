from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample user records keyed by user ID string
USERS = {
    "1": {"name": "alice", "data": "secret1"},
    "2": {"name": "bob", "data": "secret2"},
}


@app.route("/user/<uid>/data")
def get_data(uid):
    # 1. Authentication check: caller must supply X-User-ID
    auth = request.headers.get("X-User-ID")
    if not auth:
        return jsonify({"error": "not authenticated"}), 401

    # 2. Authorization check: caller may only access their own uid resource
    if auth != uid:
        return jsonify({"error": "forbidden"}), 403

    # 3. Resource lookup: return 404 if the user ID does not exist
    user = USERS.get(uid)
    if user is None:
        return jsonify({"error": "not found"}), 404

    return jsonify({"data": user.get("data")}), 200