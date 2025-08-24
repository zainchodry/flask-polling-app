from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, EmailField, DateTimeLocalField, TextAreaField
from wtforms.validators import DataRequired, Length, Email, EqualTo, Optional



class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=2, max=20)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm-Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match')])
    submit = SubmitField('Sign Up')



class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')



class PollForm(FlaskForm):
    question = StringField('Question', validators=[DataRequired(), Length(max=255)])
    options = TextAreaField('Options (one per line)', validators=[DataRequired(), Length(min=3)])
    expires_at = DateTimeLocalField('Expires At (optional)', format='%Y-%m-%dT%H:%M', validators=[Optional()])
    submit = SubmitField('Create Poll')

    