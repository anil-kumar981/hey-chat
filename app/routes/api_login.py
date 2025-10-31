from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for, flash
from twilio.rest import Client
from app import db
from app.model import User
import os, random

login_bp = Blueprint('api_login', __name__, url_prefix='/api/login')

# Load Twilio credentials from environment variables
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_phone = os.getenv("TWILIO_PHONE_NUMBER")

client = Client(account_sid, auth_token)

@login_bp.route('/phone_number', methods=['GET', 'POST'])
def phone_number():
    if request.method == 'POST':
        data = request.get_json()
        phone_number = data.get('phone_number')

        if not phone_number:
            return jsonify({'error': 'Phone number is required'}), 400

        otp = str(random.randint(100000, 999999))
        session['otp'] = otp
        session['phone_number'] = phone_number

        try:
            client.messages.create(
                body=f"Your verification code is {otp}",
                from_=twilio_phone,
                to=phone_number
            )
            return jsonify({'message': 'OTP sent successfully', 'success': True}), 200
        except Exception as e:
            return jsonify({'error': str(e), 'success': False}), 500

    return render_template('phone_number.html')


@login_bp.route('/verify-otp', methods=['GET', 'POST'])
def verify_otp():
    if request.method == 'POST':
        data = request.get_json()
        user_otp = data.get('otp')

        if user_otp == session.get('otp'):
            phone_number = session.pop('phone_number', None)
            session.pop('otp', None)

            user = User.query.filter_by(phone_number=phone_number).first()
            if not user:
                user = User(phone_number=phone_number)
                db.session.add(user)
                db.session.commit()

            return jsonify({'message': 'Phone number verified successfully', 'user_id': user.id, 'success': True}), 200
        else:
            return jsonify({'error': 'Invalid OTP', 'success': False}), 400

    return render_template('verify_otp.html')


@login_bp.route('/enter-name', methods=['GET', 'POST'])
def enter_name():
    if request.method == 'POST':
        data = request.get_json()
        name = data.get('name')
        phone_number = session.get('phone_number')

        if not name or not phone_number:
            return jsonify({'error': 'Name or phone number missing', 'success': False}), 400

        user = User.query.filter_by(phone_number=phone_number).first()
        if not user:
            return jsonify({'error': 'User not found', 'success': False}), 404

        user.name = name
        db.session.commit()

        return jsonify({'message': 'Name saved successfully', 'success': True, 'user_id': user.id}), 200

    return render_template('enter_name.html')
