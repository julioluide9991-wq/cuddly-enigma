# 🎯 GUIA RÁPIDO - Order Master com API REST

## ✅ Status: Backend Criado e Funcionando!

O servidor backend está pronto e funcionando localmente. Agora você precisa hospedá-lo online para que os dispositivos possam se sincronizar.

---

## 📋 Passos para Configurar

### **Passo 1: Hospedar o Backend (Grátis)**

Escolha uma das opções gratuitas:

#### **Opção A: Render.com** (Mais Fácil - Recomendado)

1. **Acesse**: https://render.com e crie uma conta
2. **Clique em "New +"** → **Web Service**
3. **Build Command**: `pip install -r requirements.txt`
4. **Start Command**: `python app.py`
5. **Instância**: Selecione **Free**
6. **Deploy!**
7. **Copie a URL** que o Render criar (ex: `https://order-master-api-xxx.onrender.com`)

**Tempo estimado**: 5-10 minutos

#### **Opção B: Railway.app**

1. **Acesse**: https://railway.app e crie uma conta
2. **New Project** → **Deploy from GitHub repo**
3. O Railway detecta automaticamente as dependências
4. **Deploy**
5. **Copie a URL** gerada

**Tempo estimado**: 5 minutos

---

### **Passo 2: Atualizar Flutter App**

Depois de hospedar, você receberá uma URL tipo:
```
https://order-master-api-xxx.onrender.com
```

**Altere** no arquivo `lib/services/api_service.dart`:

```dart
static const String baseUrl = 'https://SUA-URL-AQUI.onrender.com';
```

---

### **Passo 3: Gerar Novo APK**

Depois de atualizar a URL, gere um novo APK:

```bash
cd /home/user/flutter_app
flutter build apk --release
```

---

## 🎉 Pronto!

Agora quando você instalar o APK em **qualquer dispositivo**, todos estarão conectados ao **mesmo backend na nuvem** e **compartilharão os mesmos dados**!

---

## 📱 Teste de Sincronização

1. **Instale o APK** no Dispositivo 1
2. **Instale o APK** no Dispositivo 2
3. **Faça login** em ambos (ex: `leader@ordermaster.com`)
4. **Crie uma ordem** no Dispositivo 1
5. **Atualize a lista** no Dispositivo 2
6. **✅ A ordem aparecerá nos dois!**

---

## 🗄️ Dados Pré-cadastrados

O backend já vem com:
- ✅ 5 usuários de teste
- ✅ 3 ordens de serviço de exemplo
- ✅ 2 solicitações de compra

### Usuários de Teste:

| Email | Senha | Role |
|-------|-------|------|
| admin@ordermaster.com | admin123 | PCM |
| gestor@ordermaster.com | gestor123 | Gestor |
| leader@ordermaster.com | leader123 | Líder |
| executor@ordermaster.com | executor123 | Executante |
| executor2@ordermaster.com | executor123 | Executante |

---

## ⚠️ Importante: Limitações do Plano Gratuito

### **Render.com**:
- ✅ Grátis para sempre
- ⏰ Hiberna após 15 min de inatividade
- 🐢 Primeira requisição após hibernar: 30-60 segundos
- 💾 Banco SQLite é **efêmero** (dados resetam ao reiniciar servidor)
- 📊 750 horas/mês

**Solução para hibernação**: Use um serviço como **UptimeRobot** (gratuito) para fazer ping a cada 10 minutos e manter o servidor ativo.

### **Railway.app**:
- ✅ $5 USD de crédito grátis/mês
- ⚡ Não hiberna
- 💾 Banco SQLite é **efêmero**
- 📊 ~500 horas/mês

---

## 🚀 Melhorias Futuras (Opcional)

Para uso em produção real, considere:

1. **Banco Persistente**: Migrar SQLite para PostgreSQL/MySQL
2. **Autenticação JWT**: Tokens seguros em vez de senha simples
3. **Firebase Firestore**: Sincronização em tempo real
4. **Push Notifications**: Notificar usuários de novas ordens
5. **Backup Automático**: Salvar dados regularmente

---

## 📞 Precisa de Ajuda?

Caso tenha dúvidas sobre:
- ❓ Como hospedar o backend
- ❓ Como conectar múltiplos dispositivos
- ❓ Erros de sincronização

**Me avise que eu ajudo!** 😊

---

**🎯 Próximo Passo**: Hospedar o backend no Render.com (5-10 minutos)
