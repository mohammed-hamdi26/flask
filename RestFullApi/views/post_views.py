from flask.views import MethodView, View
from flask import render_template, redirect, url_for, request, jsonify
from models import Post, Comment

# from forms import PostForm
from db import db


class PostView(MethodView):
    def get(self):
        posts = Post.query.all()
        data = []

        return jsonify(
            {
                "posts": [post.to_dict() for post in posts],
            }
        )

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
        return jsonify(new_post.to_dict())


class PostDetailView(MethodView):
    def get(self, id):

        post = Post.query.get(id)

        if not post:
            return jsonify({"error": "post not found"}), 404
        print(post)

        return jsonify(post.to_dict()), 200

    def delete(self, id):
        post = Post.query.get(id)

        if not post:
            return jsonify({"error": "post not found"}), 404

        db.session.delete(post)
        db.session.commit()

        return jsonify({"message": "post deleted"}), 200

    def put(self, id):
        post = Post.query.get(id)

        if not post:
            return jsonify({"error": "post not found"}), 404

        post.title = request.json.get("title", post.title)
        post.content = request.json.get("content", post.content)
        post.author = request.json.get("author", post.author)

        db.session.commit()

        return jsonify(post.to_dict()), 200


class CommentView(MethodView):

    def post(self, id):
        post = Post.query.get(id)
        if post:
            content = request.form["content"]
            author = request.form["author"]
            new_comment = Comment(content=content, author=author, post_id=id)
            db.session.add(new_comment)
            db.session.commit()
            return (
                jsonify({"comment": new_comment.to_dict(), "message": "comment added"}),
                200,
            )
        return jsonify({"error": "post not found"}), 404
