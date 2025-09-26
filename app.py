# Import necessary modules from Flask
from flask import Flask, jsonify, request

# Initialize a Flask application
app = Flask(__name__)

# In-memory data store (a list of dictionaries) to act as a simple database
users = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"}
]
# A counter to generate new user IDs
next_id = 3

# --- API Endpoints ---

# GET /users - Retrieve all users
@app.route('/users', methods=['GET'])
def get_users():
    """Returns a list of all users."""
    return jsonify(users)

# GET /users/<id> - Retrieve a single user by their ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Returns a single user if found, otherwise a 404 error."""
    user = next((user for user in users if user['id'] == user_id), None)
    if user:
        return jsonify(user)
    else:
        return jsonify({"error": "User not found"}), 404

# POST /users - Create a new user
@app.route('/users', methods=['POST'])
def create_user():
    """Creates a new user from the provided JSON data."""
    global next_id
    if not request.json or 'name' not in request.json or 'email' not in request.json:
        return jsonify({"error": "Missing name or email in request body"}), 400

    new_user = {
        'id': next_id,
        'name': request.json['name'],
        'email': request.json['email']
    }
    users.append(new_user)
    next_id += 1
    # Return the newly created user with a 201 Created status code
    return jsonify(new_user), 201

# PUT /users/<id> - Update an existing user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Updates an existing user's information."""
    user = next((user for user in users if user['id'] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404

    # Update fields if they exist in the request JSON
    user['name'] = request.json.get('name', user['name'])
    user['email'] = request.json.get('email', user['email'])
    return jsonify(user)

# DELETE /users/<id> - Delete a user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Deletes a user from the database."""
    global users
    user = next((user for user in users if user['id'] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404

    users = [u for u in users if u['id'] != user_id]
    return jsonify({"success": True, "message": f"User with ID {user_id} deleted."})


# This block runs the app when the script is executed directly
if __name__ == '__main__':
    # debug=True enables auto-reloading when code changes
    app.run(debug=True)