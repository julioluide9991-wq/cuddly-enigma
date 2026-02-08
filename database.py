import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any, Optional

class Database:
    def __init__(self, db_path: str = 'order_master.db'):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Criar todas as tabelas do banco de dados"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabela de Usuários
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            phone TEXT,
            avatar_url TEXT,
            team_member_ids TEXT,
            created_at TEXT NOT NULL
        )
        ''')
        
        # Tabela de Ordens de Serviço
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL,
            priority TEXT NOT NULL,
            client_name TEXT NOT NULL,
            client_phone TEXT,
            address TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            created_by TEXT NOT NULL,
            created_by_name TEXT NOT NULL,
            leader_id TEXT,
            leader_name TEXT,
            executor_id TEXT,
            executor_name TEXT,
            estimated_hours REAL,
            created_at TEXT NOT NULL,
            started_at TEXT,
            completed_at TEXT,
            FOREIGN KEY (created_by) REFERENCES users (id),
            FOREIGN KEY (leader_id) REFERENCES users (id),
            FOREIGN KEY (executor_id) REFERENCES users (id)
        )
        ''')
        
        # Tabela de Peças Usadas
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS used_parts (
            id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            part_id TEXT NOT NULL,
            part_name TEXT NOT NULL,
            part_code TEXT NOT NULL,
            quantity_used INTEGER NOT NULL,
            used_at TEXT NOT NULL,
            used_by TEXT NOT NULL,
            used_by_name TEXT NOT NULL,
            notes TEXT,
            FOREIGN KEY (order_id) REFERENCES orders (id),
            FOREIGN KEY (used_by) REFERENCES users (id)
        )
        ''')
        
        # Tabela de Registros de Tempo
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS time_entries (
            id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            user_id TEXT NOT NULL,
            user_name TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT,
            duration_minutes INTEGER,
            notes TEXT,
            FOREIGN KEY (order_id) REFERENCES orders (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
        ''')
        
        # Tabela de Solicitações de Compra
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchase_requests (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            estimated_cost REAL NOT NULL,
            status TEXT NOT NULL,
            priority TEXT NOT NULL,
            requested_by TEXT NOT NULL,
            requested_by_name TEXT NOT NULL,
            approved_by TEXT,
            approved_by_name TEXT,
            order_id TEXT,
            created_at TEXT NOT NULL,
            approved_at TEXT,
            FOREIGN KEY (requested_by) REFERENCES users (id),
            FOREIGN KEY (approved_by) REFERENCES users (id),
            FOREIGN KEY (order_id) REFERENCES orders (id)
        )
        ''')
        
        # Tabela de Mensagens (Chat)
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id TEXT PRIMARY KEY,
            conversation_id TEXT NOT NULL,
            sender_id TEXT NOT NULL,
            sender_name TEXT NOT NULL,
            sender_avatar TEXT,
            message_text TEXT NOT NULL,
            image_path TEXT,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (sender_id) REFERENCES users (id)
        )
        ''')
        
        # Tabela de Sugestões
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS suggestions (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            status TEXT NOT NULL,
            submitted_by TEXT NOT NULL,
            submitted_by_name TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (submitted_by) REFERENCES users (id)
        )
        ''')
        
        conn.commit()
        conn.close()
        print("✅ Database initialized successfully")
    
    def seed_initial_data(self):
        """Popular banco com dados iniciais"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Verificar se já existem usuários
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] > 0:
            print("ℹ️  Database already has data, skipping seed")
            conn.close()
            return
        
        print("🌱 Seeding initial data...")
        
        # Usuários de teste
        users = [
            {
                'id': 'user_pcm_001',
                'name': 'Admin PCM',
                'email': 'admin@ordermaster.com',
                'password': 'admin123',
                'role': 'pcm',
                'phone': '(11) 99999-0001',
                'avatar_url': None,
                'team_member_ids': json.dumps([]),
                'created_at': datetime.now().isoformat()
            },
            {
                'id': 'user_gestor_001',
                'name': 'Carlos Gestor',
                'email': 'gestor@ordermaster.com',
                'password': 'gestor123',
                'role': 'gestor',
                'phone': '(11) 99999-0002',
                'avatar_url': None,
                'team_member_ids': json.dumps([]),
                'created_at': datetime.now().isoformat()
            },
            {
                'id': 'user_leader_001',
                'name': 'João Líder',
                'email': 'leader@ordermaster.com',
                'password': 'leader123',
                'role': 'leader',
                'phone': '(11) 99999-0003',
                'avatar_url': None,
                'team_member_ids': json.dumps(['user_executor_001', 'user_executor_002']),
                'created_at': datetime.now().isoformat()
            },
            {
                'id': 'user_executor_001',
                'name': 'Pedro Executante',
                'email': 'executor@ordermaster.com',
                'password': 'executor123',
                'role': 'executor',
                'phone': '(11) 99999-0004',
                'avatar_url': None,
                'team_member_ids': json.dumps([]),
                'created_at': datetime.now().isoformat()
            },
            {
                'id': 'user_executor_002',
                'name': 'Maria Executante',
                'email': 'executor2@ordermaster.com',
                'password': 'executor123',
                'role': 'executor',
                'phone': '(11) 99999-0005',
                'avatar_url': None,
                'team_member_ids': json.dumps([]),
                'created_at': datetime.now().isoformat()
            }
        ]
        
        for user in users:
            cursor.execute('''
            INSERT INTO users (id, name, email, password, role, phone, avatar_url, team_member_ids, created_at)
            VALUES (:id, :name, :email, :password, :role, :phone, :avatar_url, :team_member_ids, :created_at)
            ''', user)
        
        # Ordens de Serviço de exemplo
        orders = [
            {
                'id': 'order_001',
                'title': 'Manutenção Elétrica - Loja Centro',
                'description': 'Verificar e reparar sistema elétrico da loja. Trocar disjuntores e verificar aterramento.',
                'status': 'in_progress',
                'priority': 'high',
                'client_name': 'Loja XYZ Ltda',
                'client_phone': '(11) 3333-4444',
                'address': 'Rua das Flores, 123 - Centro - São Paulo/SP',
                'latitude': -23.5505,
                'longitude': -46.6333,
                'created_by': 'user_gestor_001',
                'created_by_name': 'Carlos Gestor',
                'leader_id': 'user_leader_001',
                'leader_name': 'João Líder',
                'executor_id': 'user_executor_001',
                'executor_name': 'Pedro Executante',
                'estimated_hours': 4.0,
                'created_at': datetime.now().isoformat(),
                'started_at': datetime.now().isoformat(),
                'completed_at': None
            },
            {
                'id': 'order_002',
                'title': 'Instalação de Ar Condicionado',
                'description': 'Instalar 3 aparelhos de ar condicionado Split 12.000 BTUs no escritório.',
                'status': 'pending',
                'priority': 'medium',
                'client_name': 'Empresa ABC S.A.',
                'client_phone': '(11) 2222-3333',
                'address': 'Av. Paulista, 1000 - Bela Vista - São Paulo/SP',
                'latitude': -23.5629,
                'longitude': -46.6544,
                'created_by': 'user_gestor_001',
                'created_by_name': 'Carlos Gestor',
                'leader_id': 'user_leader_001',
                'leader_name': 'João Líder',
                'executor_id': None,
                'executor_name': None,
                'estimated_hours': 6.0,
                'created_at': datetime.now().isoformat(),
                'started_at': None,
                'completed_at': None
            },
            {
                'id': 'order_003',
                'title': 'Reparo Hidráulico Urgente',
                'description': 'Vazamento no banheiro principal. Cliente relata água escorrendo pela parede.',
                'status': 'pending',
                'priority': 'urgent',
                'client_name': 'Condomínio Residencial Sol',
                'client_phone': '(11) 4444-5555',
                'address': 'Rua dos Girassóis, 456 - Jardim Europa - São Paulo/SP',
                'latitude': -23.5733,
                'longitude': -46.6821,
                'created_by': 'user_gestor_001',
                'created_by_name': 'Carlos Gestor',
                'leader_id': 'user_leader_001',
                'leader_name': 'João Líder',
                'executor_id': 'user_executor_002',
                'executor_name': 'Maria Executante',
                'estimated_hours': 3.0,
                'created_at': datetime.now().isoformat(),
                'started_at': None,
                'completed_at': None
            }
        ]
        
        for order in orders:
            cursor.execute('''
            INSERT INTO orders (id, title, description, status, priority, client_name, client_phone, 
                address, latitude, longitude, created_by, created_by_name, leader_id, leader_name, 
                executor_id, executor_name, estimated_hours, created_at, started_at, completed_at)
            VALUES (:id, :title, :description, :status, :priority, :client_name, :client_phone,
                :address, :latitude, :longitude, :created_by, :created_by_name, :leader_id, :leader_name,
                :executor_id, :executor_name, :estimated_hours, :created_at, :started_at, :completed_at)
            ''', order)
        
        # Solicitações de Compra de exemplo
        purchase_requests = [
            {
                'id': 'request_001',
                'title': 'Disjuntores 20A',
                'description': 'Necessário 10 disjuntores de 20A para manutenção elétrica',
                'estimated_cost': 350.00,
                'status': 'pending',
                'priority': 'high',
                'requested_by': 'user_leader_001',
                'requested_by_name': 'João Líder',
                'approved_by': None,
                'approved_by_name': None,
                'order_id': 'order_001',
                'created_at': datetime.now().isoformat(),
                'approved_at': None
            },
            {
                'id': 'request_002',
                'title': 'Tubos PVC 100mm',
                'description': '5 metros de tubo PVC 100mm para reparo hidráulico',
                'estimated_cost': 85.00,
                'status': 'approved',
                'priority': 'urgent',
                'requested_by': 'user_executor_002',
                'requested_by_name': 'Maria Executante',
                'approved_by': 'user_leader_001',
                'approved_by_name': 'João Líder',
                'order_id': 'order_003',
                'created_at': datetime.now().isoformat(),
                'approved_at': datetime.now().isoformat()
            }
        ]
        
        for request in purchase_requests:
            cursor.execute('''
            INSERT INTO purchase_requests (id, title, description, estimated_cost, status, priority,
                requested_by, requested_by_name, approved_by, approved_by_name, order_id, created_at, approved_at)
            VALUES (:id, :title, :description, :estimated_cost, :status, :priority,
                :requested_by, :requested_by_name, :approved_by, :approved_by_name, :order_id, :created_at, :approved_at)
            ''', request)
        
        conn.commit()
        conn.close()
        print("✅ Initial data seeded successfully")
        print("   - 5 users created")
        print("   - 3 orders created")
        print("   - 2 purchase requests created")
