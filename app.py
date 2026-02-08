from flask import Flask, request, jsonify
from flask_cors import CORS
from database import Database
import json
from datetime import datetime
from typing import Dict, List, Any

app = Flask(__name__)
CORS(app)  # Permitir requisições de qualquer origem

# Inicializar banco de dados
db = Database()
db.seed_initial_data()

# ==================== HELPER FUNCTIONS ====================

def row_to_dict(row) -> Dict[str, Any]:
    """Converter sqlite3.Row para dict"""
    return dict(zip(row.keys(), row))

def parse_json_field(value: str) -> List:
    """Parse JSON string para lista"""
    if value:
        try:
            return json.loads(value)
        except:
            return []
    return []

# ==================== AUTH ENDPOINTS ====================

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Autenticar usuário"""
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({'error': 'Email e senha são obrigatórios'}), 400
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE email = ? AND password = ?', (email, password))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        user_dict = row_to_dict(user)
        user_dict['team_member_ids'] = parse_json_field(user_dict.get('team_member_ids'))
        return jsonify({'success': True, 'user': user_dict})
    else:
        return jsonify({'success': False, 'error': 'Email ou senha inválidos'}), 401

# ==================== USERS ENDPOINTS ====================

@app.route('/api/users', methods=['GET'])
def get_users():
    """Listar todos os usuários"""
    role = request.args.get('role')
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    if role:
        cursor.execute('SELECT * FROM users WHERE role = ?', (role,))
    else:
        cursor.execute('SELECT * FROM users')
    
    users = cursor.fetchall()
    conn.close()
    
    users_list = []
    for user in users:
        user_dict = row_to_dict(user)
        user_dict['team_member_ids'] = parse_json_field(user_dict.get('team_member_ids'))
        users_list.append(user_dict)
    
    return jsonify(users_list)

@app.route('/api/users/<user_id>', methods=['GET'])
def get_user(user_id):
    """Obter usuário por ID"""
    conn = db.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        user_dict = row_to_dict(user)
        user_dict['team_member_ids'] = parse_json_field(user_dict.get('team_member_ids'))
        return jsonify(user_dict)
    else:
        return jsonify({'error': 'Usuário não encontrado'}), 404

@app.route('/api/users', methods=['POST'])
def create_user():
    """Criar novo usuário"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        team_member_ids_json = json.dumps(data.get('team_member_ids', []))
        
        cursor.execute('''
        INSERT INTO users (id, name, email, password, role, phone, avatar_url, team_member_ids, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['id'],
            data['name'],
            data['email'],
            data['password'],
            data['role'],
            data.get('phone'),
            data.get('avatar_url'),
            team_member_ids_json,
            data.get('created_at', datetime.now().isoformat())
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'id': data['id']}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

@app.route('/api/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    """Atualizar usuário"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        team_member_ids_json = json.dumps(data.get('team_member_ids', []))
        
        cursor.execute('''
        UPDATE users SET 
            name = ?, email = ?, password = ?, role = ?, phone = ?, 
            avatar_url = ?, team_member_ids = ?
        WHERE id = ?
        ''', (
            data['name'],
            data['email'],
            data['password'],
            data['role'],
            data.get('phone'),
            data.get('avatar_url'),
            team_member_ids_json,
            user_id
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

# ==================== ORDERS ENDPOINTS ====================

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Listar todas as ordens"""
    conn = db.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM orders ORDER BY created_at DESC')
    orders = cursor.fetchall()
    conn.close()
    
    return jsonify([row_to_dict(order) for order in orders])

@app.route('/api/orders/<order_id>', methods=['GET'])
def get_order(order_id):
    """Obter ordem por ID"""
    conn = db.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM orders WHERE id = ?', (order_id,))
    order = cursor.fetchone()
    conn.close()
    
    if order:
        return jsonify(row_to_dict(order))
    else:
        return jsonify({'error': 'Ordem não encontrada'}), 404

@app.route('/api/orders', methods=['POST'])
def create_order():
    """Criar nova ordem"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        INSERT INTO orders (id, title, description, status, priority, client_name, client_phone,
            address, latitude, longitude, created_by, created_by_name, leader_id, leader_name,
            executor_id, executor_name, estimated_hours, created_at, started_at, completed_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['id'],
            data['title'],
            data['description'],
            data['status'],
            data['priority'],
            data['client_name'],
            data.get('client_phone'),
            data['address'],
            data.get('latitude'),
            data.get('longitude'),
            data['created_by'],
            data['created_by_name'],
            data.get('leader_id'),
            data.get('leader_name'),
            data.get('executor_id'),
            data.get('executor_name'),
            data.get('estimated_hours'),
            data.get('created_at', datetime.now().isoformat()),
            data.get('started_at'),
            data.get('completed_at')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'id': data['id']}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

@app.route('/api/orders/<order_id>', methods=['PUT'])
def update_order(order_id):
    """Atualizar ordem"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        UPDATE orders SET
            title = ?, description = ?, status = ?, priority = ?, client_name = ?, client_phone = ?,
            address = ?, latitude = ?, longitude = ?, leader_id = ?, leader_name = ?,
            executor_id = ?, executor_name = ?, estimated_hours = ?, started_at = ?, completed_at = ?
        WHERE id = ?
        ''', (
            data['title'],
            data['description'],
            data['status'],
            data['priority'],
            data['client_name'],
            data.get('client_phone'),
            data['address'],
            data.get('latitude'),
            data.get('longitude'),
            data.get('leader_id'),
            data.get('leader_name'),
            data.get('executor_id'),
            data.get('executor_name'),
            data.get('estimated_hours'),
            data.get('started_at'),
            data.get('completed_at'),
            order_id
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

# ==================== USED PARTS ENDPOINTS ====================

@app.route('/api/used-parts', methods=['GET'])
def get_used_parts():
    """Listar peças usadas"""
    order_id = request.args.get('order_id')
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    if order_id:
        cursor.execute('SELECT * FROM used_parts WHERE order_id = ? ORDER BY used_at DESC', (order_id,))
    else:
        cursor.execute('SELECT * FROM used_parts ORDER BY used_at DESC')
    
    parts = cursor.fetchall()
    conn.close()
    
    return jsonify([row_to_dict(part) for part in parts])

@app.route('/api/used-parts', methods=['POST'])
def create_used_part():
    """Registrar peça usada"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        INSERT INTO used_parts (id, order_id, part_id, part_name, part_code, quantity_used,
            used_at, used_by, used_by_name, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['id'],
            data['order_id'],
            data['part_id'],
            data['part_name'],
            data['part_code'],
            data['quantity_used'],
            data.get('used_at', datetime.now().isoformat()),
            data['used_by'],
            data['used_by_name'],
            data.get('notes')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'id': data['id']}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

# ==================== TIME ENTRIES ENDPOINTS ====================

@app.route('/api/time-entries', methods=['GET'])
def get_time_entries():
    """Listar registros de tempo"""
    order_id = request.args.get('order_id')
    user_id = request.args.get('user_id')
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    if order_id:
        cursor.execute('SELECT * FROM time_entries WHERE order_id = ? ORDER BY start_time DESC', (order_id,))
    elif user_id:
        cursor.execute('SELECT * FROM time_entries WHERE user_id = ? ORDER BY start_time DESC', (user_id,))
    else:
        cursor.execute('SELECT * FROM time_entries ORDER BY start_time DESC')
    
    entries = cursor.fetchall()
    conn.close()
    
    return jsonify([row_to_dict(entry) for entry in entries])

@app.route('/api/time-entries', methods=['POST'])
def create_time_entry():
    """Registrar tempo"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        INSERT INTO time_entries (id, order_id, user_id, user_name, start_time, end_time, duration_minutes, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['id'],
            data['order_id'],
            data['user_id'],
            data['user_name'],
            data['start_time'],
            data.get('end_time'),
            data.get('duration_minutes'),
            data.get('notes')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'id': data['id']}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

@app.route('/api/time-entries/<entry_id>', methods=['PUT'])
def update_time_entry(entry_id):
    """Atualizar registro de tempo"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        UPDATE time_entries SET end_time = ?, duration_minutes = ?, notes = ?
        WHERE id = ?
        ''', (
            data.get('end_time'),
            data.get('duration_minutes'),
            data.get('notes'),
            entry_id
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

# ==================== PURCHASE REQUESTS ENDPOINTS ====================

@app.route('/api/purchase-requests', methods=['GET'])
def get_purchase_requests():
    """Listar solicitações de compra"""
    status = request.args.get('status')
    requested_by = request.args.get('requested_by')
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    if status:
        cursor.execute('SELECT * FROM purchase_requests WHERE status = ? ORDER BY created_at DESC', (status,))
    elif requested_by:
        cursor.execute('SELECT * FROM purchase_requests WHERE requested_by = ? ORDER BY created_at DESC', (requested_by,))
    else:
        cursor.execute('SELECT * FROM purchase_requests ORDER BY created_at DESC')
    
    requests = cursor.fetchall()
    conn.close()
    
    return jsonify([row_to_dict(req) for req in requests])

@app.route('/api/purchase-requests', methods=['POST'])
def create_purchase_request():
    """Criar solicitação de compra"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        INSERT INTO purchase_requests (id, title, description, estimated_cost, status, priority,
            requested_by, requested_by_name, approved_by, approved_by_name, order_id, created_at, approved_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['id'],
            data['title'],
            data['description'],
            data['estimated_cost'],
            data['status'],
            data['priority'],
            data['requested_by'],
            data['requested_by_name'],
            data.get('approved_by'),
            data.get('approved_by_name'),
            data.get('order_id'),
            data.get('created_at', datetime.now().isoformat()),
            data.get('approved_at')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'id': data['id']}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

@app.route('/api/purchase-requests/<request_id>', methods=['PUT'])
def update_purchase_request(request_id):
    """Atualizar solicitação de compra"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        UPDATE purchase_requests SET
            status = ?, approved_by = ?, approved_by_name = ?, approved_at = ?
        WHERE id = ?
        ''', (
            data['status'],
            data.get('approved_by'),
            data.get('approved_by_name'),
            data.get('approved_at'),
            request_id
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

# ==================== MESSAGES ENDPOINTS ====================

@app.route('/api/messages', methods=['GET'])
def get_messages():
    """Listar mensagens"""
    conversation_id = request.args.get('conversation_id')
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    if conversation_id:
        cursor.execute('SELECT * FROM messages WHERE conversation_id = ? ORDER BY timestamp ASC', (conversation_id,))
    else:
        cursor.execute('SELECT * FROM messages ORDER BY timestamp DESC')
    
    messages = cursor.fetchall()
    conn.close()
    
    return jsonify([row_to_dict(msg) for msg in messages])

@app.route('/api/messages', methods=['POST'])
def create_message():
    """Enviar mensagem"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        INSERT INTO messages (id, conversation_id, sender_id, sender_name, sender_avatar, message_text, image_path, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['id'],
            data['conversation_id'],
            data['sender_id'],
            data['sender_name'],
            data.get('sender_avatar'),
            data['message_text'],
            data.get('image_path'),
            data.get('timestamp', datetime.now().isoformat())
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'id': data['id']}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

# ==================== SUGGESTIONS ENDPOINTS ====================

@app.route('/api/suggestions', methods=['GET'])
def get_suggestions():
    """Listar sugestões"""
    conn = db.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM suggestions ORDER BY created_at DESC')
    suggestions = cursor.fetchall()
    conn.close()
    
    return jsonify([row_to_dict(sug) for sug in suggestions])

@app.route('/api/suggestions', methods=['POST'])
def create_suggestion():
    """Criar sugestão"""
    data = request.json
    
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
        INSERT INTO suggestions (id, title, description, category, status, submitted_by, submitted_by_name, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['id'],
            data['title'],
            data['description'],
            data['category'],
            data['status'],
            data['submitted_by'],
            data['submitted_by_name'],
            data.get('created_at', datetime.now().isoformat())
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'id': data['id']}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

# ==================== HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'message': 'Order Master API is running',
        'timestamp': datetime.now().isoformat()
    })

# ==================== MAIN ====================

if __name__ == '__main__':
    print("🚀 Starting Order Master API Server...")
    print("📡 Server running on http://0.0.0.0:5000")
    print("📚 API Documentation:")
    print("   - Health: GET /api/health")
    print("   - Auth: POST /api/auth/login")
    print("   - Users: GET/POST /api/users")
    print("   - Orders: GET/POST /api/orders")
    print("   - Messages: GET/POST /api/messages")
    print("   - Purchase Requests: GET/POST /api/purchase-requests")
    app.run(host='0.0.0.0', port=5000, debug=True)
