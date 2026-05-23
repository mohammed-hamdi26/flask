from flask import Flask
from db import db
from config import POSTGRESS_URI

from views.post_views import PostView, PostDetailView, CommentView

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = POSTGRESS_URI

db.init_app(app)

with app.app_context():
    db.create_all()


post_view = PostView.as_view("post_view")
app.add_url_rule("/posts", view_func=post_view)

post_detail_view = PostDetailView.as_view("post_detail_view")
app.add_url_rule("/posts/<int:id>", view_func=post_detail_view)

comment_view = CommentView.as_view("comment_view")
app.add_url_rule("/add-comment/<int:id>", view_func=comment_view)


if __name__ == "__main__":
    app.run(debug=True)  # run the app in debug mode
