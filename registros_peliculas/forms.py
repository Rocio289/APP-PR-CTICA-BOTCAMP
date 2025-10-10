from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError
from datetime import datetime

class CommentForm(FlaskForm):
    persona = StringField('Nombre', validators=[DataRequired("El nombre es requerido"), Length(min=2, message="Debe tener al menos 2 caracteres")])
    comentario = TextAreaField('Comentario', validators=[DataRequired("El comentario no puede estar vacío"), Length(min=5, message="Debe tener al menos 5 caracteres")])
    
    submit = SubmitField('Guardar comentario')

    
    def validate_persona(form, field):
        if any(char.isdigit() for char in field.data):
            raise ValidationError("El nombre no puede contener números")