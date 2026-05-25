from flask import Flask, render_template_string, request, redirect
import sqlite3, os

app = Flask(__name__)
DB = 'blog.db'

def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY, title TEXT, content TEXT)')
init_db()

TEMPLATE = '''
<!DOCTYPE html>
<html><head><title>Flask Blog</title>
<style>
body{font-family:sans-serif;max-width:700px;margin:0 auto;padding:2rem 1rem;background:#1a1a2e;color:#e0e0e0}
h1{color:#00d4aa}.post{background:#16213e;padding:1rem;border-radius:8px;margin-bottom:1rem}
a{color:#e94560;text-decoration:none}form{display:flex;flex-direction:column;gap:.5rem}
input,textarea{padding:.5rem;border:none;border-radius:6px;background:#0a0a0f;color:white}
button{padding:.5rem 1rem;background:#e94560;color:white;border:none;border-radius:6px;cursor:pointer}
</style></head><body>
<h1>Flask Blog</h1>
{% block content %}{% endblock %}
</body></html>'''

@app.route('/')
def index():
    with sqlite3.connect(DB) as conn:
        posts = conn.execute('SELECT * FROM posts ORDER BY id DESC').fetchall()
    items = ''.join(f'<div class="post"><h2>{p[1]}</h2><p>{p[2]}</p></div>' for p in posts)
    return render_template_string(TEMPLATE + '<a href="/add">+ New Post</a>' + items)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        with sqlite3.connect(DB) as conn:
            conn.execute('INSERT INTO posts (title, content) VALUES (?, ?)', (request.form['title'], request.form['content']))
        return redirect('/')
    return render_template_string(TEMPLATE + '''
    <form method="post">
        <input name="title" placeholder="Title" required>
        <textarea name="content" placeholder="Content" rows="5" required></textarea>
        <button type="submit">Publish</button>
    </form>
    <a href="/">← Back</a>''')

if __name__ == '__main__':
    app.run(debug=True, port=5000)