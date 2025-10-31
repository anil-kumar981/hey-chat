from flask import Blueprint, render_template, request, jsonify
from app import db
from app.model import User
user_bp = Blueprint('api_user', __name__, url_prefix='/api/user')
@user_bp.route('/home/<int:user_id>', methods=['GET'])
def home_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return render_template('home.html', phone_number=user.phone_number, name=user.name, profile_picture=user.profile_picture,contacts=user.contacts, chat_participants=user.chat_participants, sent_messages=user.sent_messages)