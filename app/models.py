from flask_login import UserMixin
from app.extenshions import db
from datetime import datetime
from sqlalchemy import UniqueConstraint



class User(db.Model, UserMixin):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


    polls = db.relationship("Poll", backref="creator", lazy=True)
    votes = db.relationship("Vote", backref="voter", lazy=True)



class Poll(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(255), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    expires_at = db.Column(db.DateTime, nullable=True)


    options = db.relationship("Option", backref="poll", cascade="all, delete-orphan", lazy=True)
    votes = db.relationship("Vote", backref="poll", cascade="all, delete-orphan", lazy=True)


    @property
    def is_expired(self) -> bool:
        return self.expires_at is not None and datetime.utcnow() > self.expires_at




class Option(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(255), nullable=False)
    poll_id = db.Column(db.Integer, db.ForeignKey("poll.id"), nullable=False)


    votes = db.relationship("Vote", backref="option", cascade="all, delete-orphan", lazy=True)




class Vote(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    poll_id = db.Column(db.Integer, db.ForeignKey("poll.id"), nullable=False)
    option_id = db.Column(db.Integer, db.ForeignKey("option.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


    __table_args__ = (UniqueConstraint('user_id', 'poll_id', name='uq_vote_user_poll'),)