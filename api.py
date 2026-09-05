from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

# Load database from file
def load_db():
    try:
        with open('database.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def get_country_code(phone):
    phone = str(phone)
    if phone.startswith('966'):
        return '+966 (Saudi Arabia)'
    elif phone.startswith('201'):
        return '+20 (Egypt)'
    elif phone.startswith('964'):
        return '+964 (Iraq)'
    elif phone.startswith('967'):
        return '+967 (Yemen)'
    elif phone.startswith('971'):
        return '+971 (UAE)'
    elif phone.startswith('91'):
        return '+91 (India)'
    elif phone.startswith('44'):
        return '+44 (UK)'
    elif phone.startswith('1'):
        return '+1 (USA/Canada)'
    elif phone.startswith('888'):
        return '+888 (Others)'
    elif phone.startswith('90'):
        return '+90 (Turkey)'
    elif phone.startswith('92'):
        return '+92 (Pakistan)'
    elif phone.startswith('93'):
        return '+93 (Afghanistan)'
    elif phone.startswith('94'):
        return '+94 (Sri Lanka)'
    elif phone.startswith('95'):
        return '+95 (Myanmar)'
    elif phone.startswith('96'):
        return '+96 (Middle East)'
    elif phone.startswith('97'):
        return '+97 (Middle East)'
    elif phone.startswith('98'):
        return '+98 (Iran)'
    else:
        return phone[:3] if len(phone) > 3 else phone

def format_response(user, input_username=None):
    display_username = user.get('username')
    if display_username and input_username and input_username.startswith('@'):
        display_username = '@' + display_username
    
    return {
        "username": display_username,
        "phone": user.get('phone'),
        "country_code": get_country_code(user.get('phone')),
        "name": user.get('name'),
        "API DEVELOPER INFO": {
            "owner": "@ARMAANx7x",
            "developer": "@ARMAANx7x"
        }
    }

@app.route('/')
def home():
    db = load_db()
    return jsonify({
        "status": "online",
        "total_users": len(db),
        "API DEVELOPER INFO": {
            "owner": "@ARMAANx7x",
            "developer": "@ARMAANx7x"
        },
        "usage": {
            "by_username": "/api?username=beproactive10",
            "by_username_with_@": "/api?username=@beproactive10",
            "by_id": "/api?id=9277843",
            "all_users": "/all"
        }
    })

@app.route('/api')
def get_user():
    db = load_db()
    
    username = request.args.get('username')
    user_id = request.args.get('id')
    
    if not username and not user_id:
        return jsonify({"error": "Provide username or id"}), 400
    
    for user in db:
        if username:
            clean_username = username.lstrip('@')
            if user.get('username') == clean_username:
                return jsonify(format_response(user, username))
        if user_id:
            if str(user.get('id')) == str(user_id):
                return jsonify(format_response(user))
    
    return jsonify({"error": "User not found"}), 404

@app.route('/all')
def get_all():
    db = load_db()
    return jsonify(db)

@app.route('/stats')
def get_stats():
    db = load_db()
    total = len(db)
    with_username = sum(1 for u in db if u.get('username'))
    with_phone = sum(1 for u in db if u.get('phone'))
    return jsonify({
        "total_users": total,
        "users_with_username": with_username,
        "users_with_phone": with_phone
    })

@app.route('/search')
def search():
    db = load_db()
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify({"error": "No search query"}), 400
    
    results = []
    for user in db:
        username = (user.get('username') or '').lower()
        name = (user.get('name') or '').lower()
        if query in username or query in name:
            results.append(user)
    
    return jsonify({
        "query": query,
        "count": len(results),
        "results": results
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)