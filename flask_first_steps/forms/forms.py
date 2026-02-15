from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.fields.simple import TextAreaField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError

from flask_first_steps.models.models import User

"""    
    forms третій в черзі заповнення при створенні flask app

    FlaskForm - вже є класом з розширення Flask-WTF.
    описує HTML-форми як класи Python:
    - генерує потрібний HTML-код
    - автоматично перевіряє дані
    - має захист (csrf) - автоматично додає прихований токен в кожну
    форму для захисту від атак типу Cross-Site Request Forgery (підробка запитів)
    - дані мають автоматичне завантаження в form.field.data
"""

class RegistrationForm(FlaskForm):
    """
    клас RegistrationForm потрібен для того, щоб описати які
    будуть поля при реєструванні юзера
    """
    username = StringField('Ім\'я користувача', validators=[DataRequired(), Length(min=2,max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    confirm_password = PasswordField('повторіть пароль', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Зареєструватись')

    # пишемо валідатори. валідатори в назві складаються з двох частин(валідація_теЩоЗбираємосьВалідувати)

    def validate_username(self, username):
        # перевірка нового імені на наявність ідентичного. шукаємо в User(models)
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Це ім\'я вже використовується')

    def validate_email(self, email):
        # перевірка нового email на наявність ідентичного. шукаємо в User(models)
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Цей Email вже використовується')

class LoginForm(FlaskForm):
    """
    Клас для входу юзера
    """
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    submit = SubmitField('Увійти')

class PostForm(FlaskForm):
    """
    Клас створення форми для постів
    """
    title = StringField('Заголовок', validators=[DataRequired()])
    content = TextAreaField('Заголовок', validators=[DataRequired()])
    submit = SubmitField('Опублікувати')

# {{ form.email.label }} -> Заголовок 'Email'
# {{ form.email() }} -> form element/control