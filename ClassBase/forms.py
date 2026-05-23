from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Email


class CommentForm(FlaskForm):
    title = StringField(
        "title",
        validators=[DataRequired(), Length(min=5, max=200)],
        render_kw={"placeholder": "enter title", "class": "form-control"},
    )
    content = TextAreaField(
        "content",
        validators=[DataRequired(), Length(min=10, max=500)],
        render_kw={"class": "form-control"},
    )
    author = StringField(
        "autthor", validators=[DataRequired()], render_kw={"class": "form-control"}
    )
    submit = SubmitField("submit", render_kw={"class": "btn btn-primary"})
