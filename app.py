from flask import Flask, render_template, request, redirect, url_for
from markupsafe import Markup

app = Flask(__name__)

# In-memory posts store (for demo/practical)
posts = [
    {"id": 1, "title": "First Post", "content": "Hello World!\nThis is line two."},
    {"id": 2, "title": "Second Post", "content": "Another post\nwith multiple lines."}
]
_next_id = 3

# Custom filter to convert newlines to <br> safely
@app.template_filter('nl2br')
def nl2br(value):
    if value is None:
        return ""
    return Markup(value.replace('\n', '<br>'))

@app.route('/')
def index():
    return render_template('index.html', posts=posts)

@app.route('/create', methods=['GET', 'POST'])
def create():
    global _next_id
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if title:
            posts.append({"id": _next_id, "title": title, "content": content})
            _next_id += 1
        return redirect(url_for('index'))
    return render_template('create.html')

@app.route('/edit/<int:post_id>', methods=['GET', 'POST'])
def edit(post_id):
    post = next((p for p in posts if p['id'] == post_id), None)
    if post is None:
        return "Post not found", 404
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if title:
            post['title'] = title
            post['content'] = content
        return redirect(url_for('index'))
    return render_template('edit.html', post=post)

@app.route('/delete/<int:post_id>', methods=['POST'])
def delete(post_id):
    global posts
    posts = [p for p in posts if p['id'] != post_id]
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
