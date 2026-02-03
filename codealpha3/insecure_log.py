from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def login_page():
    return '''
        <h2>Insecure Login Page</h2>
        <form method="POST" action="/login">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    '''

# INSECURE: printing credentials to terminal
@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    print(f"[INSECURE LOG] Username: {username}")
    print(f"[INSECURE LOG] Password: {password}")

    return "Login successful (but insecure!)"

if __name__ == '__main__':
    app.run(debug=True)
