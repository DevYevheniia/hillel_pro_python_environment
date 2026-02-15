from email.policy import default

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime, timezone

from numpy.ma.extras import unique
from pandas.conftest import nullable_string_dtype

# в Models знаходиться опис структури БД.
    # Другий в структурі проекту який налаштовуємо.
    #
    # використання SQLAlchemy: Потужна та гнучка бібліотека, що відокремлює об'єкти від таблиць.()
    # Він тримає всі необхідні методи бдя створення моделей(таблички в БД)
    #
    # використання UserMixin для того щоб обозначати юзерів в системі. надає моделі
    # користувача стандартні методи, необхідні для роботи системи аутентифікації.

db = SQLAlchemy()
#ініцилізація класу SQLAlchemy

class User(UserMixin, db.Model):
    """
    спеціальний допоміжний клас із бібліотекиFlask - Login, який
    надає моделі користувача стандартні методи, необхідні для
    роботи системи аутентифікації

    керує сесіями користувачів (входу, виходу, перевірки прав доступу)
    """

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True,nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    posts = db.relationship('Post', backref='author', lazy=True)
    # posts - це посилання на модель в якій є всі пости створені юзером, а в юзері знаходяться дані юзера.
    # це значить що ми пов'язуємо таблицю User з таблицею Post і створюємо в них відносини

    #реалізація методу __repr__ лише для репрезентації
    def __repr__(self):
        return f"<User{self.username}>"

class Post(db.Model):
    """модель яка з'єднана з User"""

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    date_posted = db.Column(db.DateTime, default=datetime.now(timezone.utc)) # потрібен для визначення дати коли був створений пост
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    #user_id - коли буде створюватись id(user) він матиме посилання на Post,
    # в Post робимо посилання на зовнішній id ключ в user.id. це потрібно для того,
    # щоб при додаванні юзера в Post ми могли брати дані юзера які зберігаються в User

    # реалізація методу __repr__ лише для репрезентації
    def __repr__(self):
        return f"<User{self.title}>"