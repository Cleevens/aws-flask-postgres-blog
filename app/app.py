from flask import Flask, render_template_string, request, redirect, url_for #the tool that lets python act like a webserver
from flask_sqlalchemy import SQLAlchemy #the translator that talk to your postgres database
import os #to grab setting from your database

app = Flask(__name__)

# Database config from env vars (tell whre your database live)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'postgresql://postgres:password@db:5432/postgres')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Simple Post model
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)

# Create tables if they don't exist
with app.app_context():
    db.create_all()

# HTML templates (inline for simplicity)
LIST_TEMPLATE = """
<h1>Posts</h1>
<a href="/add">Add New Post</a>
<ul>
{% for post in posts %}
    <li><strong>{{ post.title }}</strong>: {{ post.content }}</li>
{% endfor %}
</ul>
"""

ADD_TEMPLATE = """
<h1>Add Post</h1>
<form method="POST">
    Title: <input type="text" name="title"><br><br>
    Content: <textarea name="content"></textarea><br><br>
    <input type="submit" value="Submit">
</form>
<a href="/">Back</a>
"""

@app.route('/')
def index():
    posts = Post.query.all()
    return render_template_string(LIST_TEMPLATE, posts=posts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        new_post = Post(title=title, content=content)
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template_string(ADD_TEMPLATE)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)