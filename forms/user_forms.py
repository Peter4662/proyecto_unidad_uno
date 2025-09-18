from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, Optional

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[Length(min=3, max=50)])
    email = StringField('Email', validators=[Email()])
    password = PasswordField('Password', validators=[Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[EqualTo('password')])
    submit = SubmitField('Registrar')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[Email()])
    password = PasswordField('Password')
    submit = SubmitField('Login')

class EditProfileForm(FlaskForm):
    username = StringField("Nombre de usuario", validators=[Length(min=3, max=50)])
    email = StringField("Correo", validators=[Email()])
    password = PasswordField("Contraseña (opcional)", validators=[Optional(), Length(min=6)])
    submit = SubmitField("Guardar cambios")

class DeleteUserForm(FlaskForm):
    submit = SubmitField("Eliminar")

