from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

tasks = []

HTML = """
<html>
<head>
    <title>Python To‑Do Application</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #4facfe, #00f2fe);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .container {
            background: white;
            padding: 25px;
            border-radius: 15px;
            width: 350px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            text-align: center;
        }

        h1 {
            margin-bottom: 20px;
        }

        form {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }

        input {
            flex: 1;
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #ccc;
        }

        button {
            padding: 10px 15px;
            border: none;
            border-radius: 8px;
            background: #4facfe;
            color: white;
            cursor: pointer;
        }

        button:hover {
            background: #007bff;
        }

        ul {
            list-style: none;
            padding: 0;
        }

        li {
            background: #f4f4f4;
            padding: 10px;
            margin-bottom: 10px;
            border-radius: 8px;
            display: flex;
            justify-content: space-between;
        }

        .delete-btn {
            text-decoration: none;
            color: white;
            background: red;
            padding: 5px 10px;
            border-radius: 6px;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>📝 Todo App</h1>

    <form action="/add" method="post">
        <input name="task" placeholder="Enter task..." required>
        <button type="submit">Add</button>
    </form>

    <ul>
        {% if tasks %}
            {% for task in tasks %}
                <li>
                    {{ task }}
                    <a href="/delete/{{ loop.index0 }}" class="delete-btn">✖</a>
                </li>
            {% endfor %}
        {% else %}
            <p>No tasks yet</p>
        {% endif %}
    </ul>
</div>

</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML, tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect(url_for('index'))

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for('index'))
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)