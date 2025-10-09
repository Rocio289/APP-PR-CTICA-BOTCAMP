from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired

class CommentForm(FlaskForm):
    persona = StringField("Tu nombre", validators=[DataRequired()])
    comentario = TextAreaField("Comentario", validators=[DataRequired()])
    submit = SubmitField("Guardar comentario")