from flask import Flask, request, render_template_string
import hashlib
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'devkey')

# Store hashed password (password = admin123)
VALID_USERNAME = "admin"
VALID_PASSWORD_HASH = hashlib.sha256("admin123".encode()).hexdigest()

login_page_html = '''
    <h2>Secure Login Page</h2>
    <form method="POST" action="/login">
        Username: <input type="text" name="username" required><br><br>
        Password: <input type="password" name="password" required><br><br>
        <input type="submit" value="Login">
    </form>
'''

@app.route('/')
def home():
    return render_template_string(login_page_html)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    password_hash = hashlib.sha256(password.encode()).hexdigest()

    if username == VALID_USERNAME and password_hash == VALID_PASSWORD_HASH:
        return "<h3>Login Successful ✅</h3>"
    else:
        return "<h3>Invalid Credentials ❌</h3>"

if __name__ == '__main__':
    app.run(debug=False)
