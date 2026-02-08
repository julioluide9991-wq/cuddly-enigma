# 🚀 Order Master Backend - Servidor REST API

Backend do aplicativo Order Master com SQLite e Flask.

## 📋 Requisitos

- Python 3.8+
- Flask 3.0.0
- Flask-CORS 4.0.0

## 🏃 Executar Localmente

```bash
# Instalar dependências
pip install -r requirements.txt

# Iniciar servidor
python app.py
```

O servidor estará rodando em `http://localhost:5000`

## 📡 Endpoints da API

### Health Check
- `GET /api/health` - Verificar status do servidor

### Autenticação
- `POST /api/auth/login` - Fazer login

### Usuários
- `GET /api/users` - Listar todos os usuários
- `GET /api/users?role=executor` - Filtrar por role
- `GET /api/users/:id` - Obter usuário específico
- `POST /api/users` - Criar novo usuário
- `PUT /api/users/:id` - Atualizar usuário

### Ordens de Serviço
- `GET /api/orders` - Listar todas as ordens
- `GET /api/orders/:id` - Obter ordem específica
- `POST /api/orders` - Criar nova ordem
- `PUT /api/orders/:id` - Atualizar ordem

### Peças Usadas
- `GET /api/used-parts` - Listar todas as peças
- `GET /api/used-parts?order_id=xxx` - Filtrar por ordem
- `POST /api/used-parts` - Registrar peça usada

### Registros de Tempo
- `GET /api/time-entries` - Listar todos os registros
- `GET /api/time-entries?order_id=xxx` - Filtrar por ordem
- `POST /api/time-entries` - Criar registro
- `PUT /api/time-entries/:id` - Atualizar registro

### Solicitações de Compra
- `GET /api/purchase-requests` - Listar todas
- `GET /api/purchase-requests?status=pending` - Filtrar por status
- `POST /api/purchase-requests` - Criar solicitação
- `PUT /api/purchase-requests/:id` - Atualizar solicitação

### Mensagens (Chat)
- `GET /api/messages` - Listar todas as mensagens
- `GET /api/messages?conversation_id=xxx` - Filtrar por conversa
- `POST /api/messages` - Enviar mensagem

### Sugestões
- `GET /api/suggestions` - Listar sugestões
- `POST /api/suggestions` - Criar sugestão

## 🌐 Deploy Gratuito

### Opção 1: Render.com (Recomendado)

1. **Criar conta no Render**: https://render.com
2. **Criar novo Web Service**:
   - Conecte seu repositório GitHub
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
   - Selecione plano **Free**
3. **Configurar variável de ambiente** (opcional):
   - `PORT=5000`
4. **Deploy automático** será feito pelo Render
5. **Copie a URL** do serviço (ex: `https://order-master-api.onrender.com`)

**⚠️ Importante Render**:
- Plano gratuito hiberna após 15 minutos de inatividade
- Primeira requisição após hibernação pode levar 30-60 segundos
- Limite de 750 horas/mês

### Opção 2: Railway.app

1. **Criar conta no Railway**: https://railway.app
2. **New Project** → **Deploy from GitHub repo**
3. **Configure**:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
4. **Deploy**
5. **Copie a URL** (ex: `https://order-master-api.up.railway.app`)

**⚠️ Importante Railway**:
- Plano gratuito: $5 de crédito/mês
- Suficiente para ~500 horas de uso
- Não hiberna automaticamente

### Opção 3: Heroku

1. **Criar conta no Heroku**: https://heroku.com
2. **Instalar Heroku CLI**
3. **Deploy via CLI**:

```bash
# Login
heroku login

# Criar app
heroku create order-master-api

# Deploy
git push heroku main

# Ver logs
heroku logs --tail
```

**⚠️ Importante Heroku**:
- Plano gratuito não existe mais (mínimo $5/mês)
- Alternativas gratuitas são melhores

### Opção 4: PythonAnywhere

1. **Criar conta**: https://www.pythonanywhere.com
2. **Upload dos arquivos** via interface web
3. **Configurar Web App**:
   - Framework: Flask
   - Python version: 3.10
   - Source code: `/home/seu_usuario/order_master_backend`
4. **Reload** o web app
5. **URL**: `https://seu_usuario.pythonanywhere.com`

**⚠️ Importante PythonAnywhere**:
- Plano gratuito: 1 web app
- CPU limitada
- Boa para testes

## 🔧 Configurar URL no App Flutter

Após fazer deploy, edite o arquivo `lib/services/api_service.dart`:

```dart
class ApiService {
  // Altere esta linha com a URL do seu servidor
  static const String baseUrl = 'https://SEU-SERVIDOR.onrender.com';
  
  // Exemplo Render:
  // static const String baseUrl = 'https://order-master-api.onrender.com';
  
  // Exemplo Railway:
  // static const String baseUrl = 'https://order-master-api.up.railway.app';
  
  // Local (apenas para desenvolvimento):
  // static const String baseUrl = 'http://localhost:5000';
}
```

## 📊 Dados Iniciais

O servidor já vem com usuários de teste:

| Email | Senha | Role |
|-------|-------|------|
| admin@ordermaster.com | admin123 | pcm |
| gestor@ordermaster.com | gestor123 | gestor |
| leader@ordermaster.com | leader123 | leader |
| executor@ordermaster.com | executor123 | executor |
| executor2@ordermaster.com | executor123 | executor |

E 3 ordens de serviço de exemplo + 2 solicitações de compra.

## 🗄️ Banco de Dados

O banco SQLite (`order_master.db`) é criado automaticamente no primeiro start.

**⚠️ Importante**: 
- Em deploy (Render/Railway), o banco é **efêmero** (dados são perdidos ao reiniciar)
- Para persistência real, migre para PostgreSQL ou MySQL
- Ou use Firebase Firestore (solução recomendada para produção)

## 🔐 Segurança

**⚠️ ATENÇÃO**: Este backend é apenas para desenvolvimento/demonstração!

**Para produção, implemente**:
- ✅ Autenticação com JWT tokens
- ✅ Hash de senhas (bcrypt)
- ✅ Rate limiting
- ✅ HTTPS obrigatório
- ✅ Validação de dados
- ✅ Sanitização de inputs
- ✅ CORS configurado corretamente

## 📝 Logs

Logs do servidor são salvos em `backend.log` (modo local).

Em produção (Render/Railway), veja logs pelo painel do serviço.

## 🐛 Troubleshooting

### Erro: "Cannot connect to server"
- Verifique se o servidor está rodando
- Teste a URL no navegador: `https://sua-url.com/api/health`
- Verifique se a URL no ApiService está correta

### Erro: "CORS policy"
- O Flask-CORS já está configurado para aceitar todas as origens
- Se o erro persistir, adicione sua origem específica em `app.py`

### Servidor Render hiberna
- Primeira requisição após hibernação demora
- Use um serviço de "keep-alive" (ex: UptimeRobot) para fazer pings

## 📞 Suporte

Para problemas ou dúvidas, verifique:
- Logs do servidor
- Status do serviço de hospedagem
- Conexão de internet do dispositivo

---

**Desenvolvido com ❤️ para Order Master**
