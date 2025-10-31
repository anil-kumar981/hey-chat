from . import db

class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    name= db.Column(db.String(64), nullable=True)
    phone_number = db.Column(db.String(20), unique=True, nullable=False)
    is_verified = db.Column(db.Boolean, default=False)
    profile_picture = db.Column(db.String(128), nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), server_onupdate=db.func.now())
    contacts = db.relationship('Contact', backref='user', lazy=True, cascade="all, delete-orphan")
    chat_participants = db.relationship('ChatParticipants', back_populates='user', cascade="all, delete-orphan")
    sent_messages = db.relationship('Messages', back_populates='sender', cascade="all, delete-orphan")
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    contact_name = db.Column(db.String(64), nullable=True)
    contact_phone_number = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), server_onupdate=db.func.now())
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

class Chats(db.Model):
    __tablename__ = 'chats'
    id = db.Column(db.Integer, primary_key=True)
    is_person_chat = db.Column(db.Boolean, default=False)
    is_ai_chat = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), server_onupdate=db.func.now())
    participants = db.relationship('ChatParticipants', back_populates='chat', cascade="all, delete-orphan")
    messages = db.relationship('Messages', back_populates='chat', cascade="all, delete-orphan")

class ChatParticipants(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    chat_id = db.Column(db.Integer, db.ForeignKey('chats.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), server_onupdate=db.func.now())
    user = db.relationship('User', back_populates='chat_participants')
    chat = db.relationship('Chats', back_populates='participants')

class Messages(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    chat_id = db.Column(db.Integer, db.ForeignKey('chats.id'), nullable=False)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    content = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, server_default=db.func.now())
    is_ai_generated = db.Column(db.Boolean, default=False)
    chat = db.relationship('Chats', back_populates='messages')
    sender = db.relationship('User', back_populates='sent_messages')