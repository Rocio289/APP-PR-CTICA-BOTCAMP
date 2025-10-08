from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length

class CommentForm(FlaskForm):
    persona = StringField("Tu nombre", validators=[DataRequired(), Length(max=100)])
    comentario = TextAreaField("Comentario", validators=[DataRequired(), Length(max=500)])
    submit = SubmitField("Enviar comentario")