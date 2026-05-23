from flask.views import MethodView, View
from flask import render_template, redirect, url_for, request
from models import Post, Comment

# from forms import PostForm
from db import db


class HomeView(MethodView):
    def get(self):
        posts = Post.query.all()
        return render_template("index.html", title="home page", posts=posts)


class AddPostView(MethodView):
    def get(self):
        # form = PostForm()
        return render_template("add-post.html", title="add post page")

    def post(self):
        print(request.form)
        title = request.form["title"]
        content = request.form["content"]
        author = request.form["author"]

        new_post = Post(
            title=title,
            content=content,
            author=author,
        )

        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for("home"))


class DetailPostView(MethodView):
    def get(self, id):
        post = Post.query.get_or_404(id)
        print(post)
        comments = Comment.query.filter_by(post_id=id).all()
        return render_template(
            "details-post.html", title="detail post page", post=post, comments=comments
        )


class UpdatePostView(MethodView):
    def get(self, id):
        post = Post.query.get_or_404(id)
        return render_template("update-post.html", title="update post page", post=post)

    def post(self, id):
        post = Post.query.get_or_404(id)
        post.title = request.form["title"]
        post.content = request.form["content"]
        post.author = request.form["author"]

        db.session.commit()
        return redirect(url_for("home"))

    def put(self, id):
        post = Post.query.get_or_404(id)
        post.title = request.form["title"]
        post.content = request.form["content"]
        post.author = request.form["author"]

        db.session.commit()
        return redirect(url_for("home"))


class DeletePostView(MethodView):
    def post(self, id):
        post = Post.query.get(id)

        if post:
            db.session.delete(post)
            db.session.commit()
        return redirect(url_for("home"))


class AddCommentView(MethodView):
    def post(self, id):
        post = Post.query.get_or_404(id)
        if post:
            content = request.form["content"]
            author = request.form["author"]
            new_comment = Comment(content=content, author=author, post_id=id)
            db.session.add(new_comment)
            db.session.commit()
            return redirect(url_for("detail_post", id=id))
