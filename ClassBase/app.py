# Task 1: Create Your First Flask App

# Requirements:
# 1. Create a file called app.py
# 2. Import Flask
# 3. Create Flask application object
# 4. Run the server on debug mode
from flask import Flask, redirect, url_for, render_template, request
from db import db
from config import POSTGRESS_URI
from models import Post, Comment
from views.post_views import (
    HomeView,
    AddPostView,
    DeletePostView,
    UpdatePostView,
    DetailPostView,
    AddCommentView,
)

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = POSTGRESS_URI

db.init_app(app)

with app.app_context():
    db.create_all()

# Task 2: Create Multiple Pages
# Create the following routes:

# /           -> Welcome Home
# /about      -> About Page
# /contact    -> Contact Page
# /


home_view = HomeView.as_view("home")
app.add_url_rule("/", view_func=home_view)


@app.route("/profile/<name>")
def profile(name):
    skills = ["python", "flask", "html", "css"]
    user_info = {"name": name, "email": f"{name}@gmail.com", "skills": skills}
    return render_template("profile.html", title="profile page", user=user_info)


add_post_view = AddPostView.as_view("add_post")
app.add_url_rule("/add-post", view_func=add_post_view)


@app.route("/contact")
def contact():
    return "<h1>contact us at: 01000000000</h1>"


add_comment_view = AddCommentView.as_view("comment")
app.add_url_rule("/add-comment/<int:post_id>", view_func=add_comment_view)
# @app.route("/add-comment/<int:post_id>", methods=["POST", "GET"])
# def add_comment(post_id):
#     post = Post.query.get_or_404(post_id)
#     if request.method == "POST":
#         content = request.form["content"]
#         author = request.form["author"]
#         new_comment = Comment(content=content, author=author, post_id=post_id)
#         db.session.add(new_comment)
#         db.session.commit()
#         return redirect(url_for("detail_post", id=post_id))


detail_post_view = DetailPostView.as_view("detail_post")
app.add_url_rule("/details-post/<int:id>", view_func=detail_post_view)


update_post_view = UpdatePostView.as_view("update_post")
app.add_url_rule("/update-post/<int:id>", view_func=update_post_view)


delete_post_view = DeletePostView.as_view("delete_post")
app.add_url_rule("/delete-post/<int:id>", view_func=delete_post_view)


@app.route("/about")
@app.route("/aboutUs")
def about():
    return "<h1>this is about page</h1>"


users = [
    {"id": 1, "name": "ahmed", "age": 25},
    {"id": 2, "name": "mohamed", "age": 30},
    {"id": 3, "name": "sara", "age": 22},
]


# Get
@app.route("/users", methods=["GET"])
def user():
    data = f"""
<!DOCTYPE html>
<html >
<head>
<title>users</title>
</head>
<body>
<h1>users data</h1>
 <ul>
    <li> id: {users[0]['id']}, name: {users[0]['name']}, age: {users[0]['age']} </li>
    <li> id: {users[1]['id']}, name: {users[1]['name']}, age: {users[1]['age']} </li>
 </ul>
</body>
</html>
"""
    return data


# post using url parameters


@app.route("/add-user/<name>/<int:age>", methods=["POST", "GET"])
def store_user(name, age):
    new_user = {"id": len(users) + 1, "name": name, "age": age}
    users.append(new_user)
    return f"user {name} added successfully"


@app.route("/users/<int:id>", methods=["GET"])
def get_user_by_id(id):
    for user in users:
        if user["id"] == id:
            return f"user found: id: {user['id']}, name: {user['name']}, age: {user['age']}"
    return "user not found"


@app.route("/users/<int:id>/delete", methods=["DELETE", "GET"])
def delete_user_by_id(id):
    for user in users:
        if user["id"] == id:
            users.remove(user)
    data = f"""
<!DOCTYPE html>
<html >
<head>
<title>users</title>
</head>
<body>
<h1>users data</h1>
<ul>
"""
    for user in users:
        data += f"<li> id: {user['id']}, name: {user['name']}, age: {user['age']} </li>"
    data += """
</ul>
</body>
</html>
"""

    return data


@app.route("/users/<int:id>/edit/<name>/<int:age>", methods=["PUT", "GET"])
def edit_user_by_id(id, name, age):
    for user in users:
        if user["id"] == id:
            user["name"] = name
            user["age"] = age
    data = f"""
<!DOCTYPE html>
<html >
<head>
<title>users</title>
</head>
<body>
<h1>users data</h1>
<ul>
"""
    for user in users:
        data += f"<li> id: {user['id']}, name: {user['name']}, age: {user['age']} </li>"
    data += """
</ul>
</body>
</html>
"""

    return data


if __name__ == "__main__":
    app.run(debug=True)  # run the app in debug mode
# @app.route("/delete-post/<int:id>", methods=["POST", "GET", "DELETE"])
# def delete_post(id):
#     post = Post.query.get(id)

#     if post:
#         db.session.delete(post)
#         db.session.commit()
#     return redirect(url_for("home"))

# @app.route("/update-post/<int:id>", methods=["POST", "GET", "PUT"])
# def update_post(id):
#     post = Post.query.get_or_404(id)
#     if request.method == "POST" or request.method == "PUT":

#         post.title = request.form["title"]
#         post.content = request.form["content"]
#         post.author = request.form["author"]

#         db.session.commit()
#         return redirect(url_for("home"))
#     return render_template("update-post.html", title="update post page", post=post)
#
# @app.route("/details-post/<int:id>")
# def detail_post(id):
#     post = Post.query.get_or_404(id)
#     comments = Comment.query.filter_by(post_id=id).all()

#     return render_template(
#         "details-post.html", title="detail post page", post=post, comments=comments
#     )

# @app.route("/")  # define a route
# def home():  # create a view function
#     posts = Post.query.all()
#     return render_template("index.html", title="home page", posts=posts)
# @app.route("/add-post", methods=["POST", "GET"])
# def add_post():
#     if request.method == "POST":
#         print(request.form)
#         title = request.form["title"]
#         content = request.form["content"]
#         author = request.form["author"]

#         new_post = Post(
#             title=title,
#             content=content,
#             author=author,
#         )

#         db.session.add(new_post)
#         db.session.commit()
#         return redirect(url_for("home"))
#     return render_template("add-post.html", title="add post page")
