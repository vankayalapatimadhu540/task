from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []


# Home Page
@app.route('/')
def home():
    return redirect(url_for('login'))


# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        return redirect(url_for('dashboard'))

    return render_template('login.html')


# Register Page
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        return redirect(url_for('login'))

    return render_template('register.html')


# Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template('index.html', tasks=tasks)


# Add Task
@app.route('/add', methods=['POST'])
def add():

    task = request.form['task']

    tasks.append(task)

    return redirect(url_for('dashboard'))


# Delete Task
@app.route('/delete/<int:index>')
def delete(index):

    if index < len(tasks):
        tasks.pop(index)

    return redirect(url_for('dashboard'))


# Edit Task
@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit(index):

    if request.method == 'POST':

        new_task = request.form['task']

        tasks[index] = new_task

        return redirect(url_for('dashboard'))

    return render_template('edit.html', task=tasks[index], index=index)


# Logout
@app.route('/logout')
def logout():
    return redirect(url_for('login'))


# Run App
if __name__ == "__main__":
    app.run(debug=True)