from flask import Flask, request, jsonify, render_template, redirect, url_for, session
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_socketio import SocketIO, emit
from models import SocratesModel
import os

app = Flask(__name__,
            template_folder='../frontend',
            static_folder='../frontend')
app.config['SECRET_KEY'] = 'your_secret_key_here'
socketio = SocketIO(app)

login_manager = LoginManager()
login_manager.init_app(app)

# Simple user store (in production, use database)
users = {'user': {'password': 'pass'}}

class User(UserMixin):
    def __init__(self, username):
        self.id = username

@login_manager.user_loader
def load_user(user_id):
    return User(user_id)

socrates = SocratesModel()

@app.route('/')
def index():
    if current_user.is_authenticated:
        return render_template('chat.html')
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username]['password'] == password:
            user = User(username)
            login_user(user)
            return redirect(url_for('index'))
        return 'Invalid credentials'
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username not in users:
            users[username] = {'password': password}
            return redirect(url_for('login'))
        return 'User already exists'
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@socketio.on('message')
@login_required
def handle_message(data):
    user_message = data['message']
    # Socratic prompt
    prompt = f"Socratic Tutor: Ask questions to stimulate critical thinking about: {user_message}"
    response = socrates.generate_response(prompt)
    emit('response', {'response': response})

if __name__ == '__main__':
    socrates.load_model()
    socketio.run(app, debug=True)