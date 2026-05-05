from flask import Flask, render_template, request, redirect, url_for, jsonify, flash

app = Flask(__name__)
app.secret_key = "secret_key_for_flash_messages"

# Dummy data for API
items = [
    {"id": 1, "name": "Item One"},
    {"id": 2, "name": "Item Two"},
]

# Home route
@app.route('/')
def index():
    return render_template('index.html', title="Home")

# Form route (GET + POST)
@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        # Basic validation
        if not name or not email:
            flash("All fields are required!", "error")
            return redirect(url_for('form'))

        if "@" not in email:
            flash("Invalid email address!", "error")
            return redirect(url_for('form'))

        flash("Form submitted successfully!", "success")
        return redirect(url_for('index'))

    return render_template('form.html', title="Form")

# REST API route
@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify({
        "status": "success",
        "data": items
    })

# Dynamic route example
@app.route('/hello/<username>')
def hello(username):
    return f"Hello, {username}!"

if __name__ == '__main__':
    app.run(debug=True)