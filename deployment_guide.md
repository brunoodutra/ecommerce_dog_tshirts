# Guia de Implantação - DogShirts E-commerce

## Visão Geral

Este documento fornece instruções completas para implantar o e-commerce DogShirts em ambiente de produção.

## Arquitetura do Sistema

### Componentes
- **Frontend**: React + Vite (SPA)
- **Backend**: Flask + SQLAlchemy (API REST)
- **Banco de Dados**: SQLite (desenvolvimento) / PostgreSQL (produção)
- **Assets**: Imagens de produtos e mockups

### Estrutura de Diretórios
```
ecommerce_dog_tshirts/
├── frontend/dog_tshirts_frontend/     # Aplicação React
├── backend/dog_tshirts_backend/       # API Flask
├── design_assets/                     # Mockups e imagens
├── architecture_plan.md               # Documentação da arquitetura
├── design_guide.md                   # Guia de design e UX
├── test_plan.md                      # Plano de testes
└── deployment_guide.md               # Este arquivo
```

## Pré-requisitos

### Servidor de Produção
- Ubuntu 20.04+ ou CentOS 8+
- Node.js 18+
- Python 3.9+
- Nginx
- PostgreSQL 13+
- SSL Certificate (Let's Encrypt recomendado)

### Ferramentas de Desenvolvimento
- Git
- Docker (opcional)
- PM2 (gerenciamento de processos)

## Preparação do Ambiente

### 1. Configuração do Servidor
```bash
# Atualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar dependências
sudo apt install -y nginx postgresql postgresql-contrib python3-pip nodejs npm git

# Instalar PM2 globalmente
sudo npm install -g pm2

# Configurar PostgreSQL
sudo -u postgres createdb dogshirts_db
sudo -u postgres createuser dogshirts_user
sudo -u postgres psql -c "ALTER USER dogshirts_user PASSWORD 'senha_segura';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE dogshirts_db TO dogshirts_user;"
```

### 2. Clonagem do Projeto
```bash
cd /var/www
sudo git clone <repository_url> dogshirts
sudo chown -R $USER:$USER /var/www/dogshirts
cd /var/www/dogshirts
```

## Implantação do Backend

### 1. Configuração do Ambiente Python
```bash
cd backend/dog_tshirts_backend

# Criar ambiente virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Instalar dependências adicionais para produção
pip install gunicorn psycopg2-binary
```

### 2. Configuração do Banco de Dados
```bash
# Criar arquivo de configuração de produção
cat > src/config.py << EOF
import os

class ProductionConfig:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'sua_chave_secreta_aqui')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 
        'postgresql://dogshirts_user:senha_segura@localhost/dogshirts_db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = False
    TESTING = False

config = ProductionConfig()
EOF
```

### 3. Atualizar main.py para Produção
```python
# Adicionar ao main.py
import os
from src.config import config

if __name__ != '__main__':
    # Configuração para produção
    app.config.from_object(config)

# Para desenvolvimento local
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
```

### 4. Inicializar Banco de Dados
```bash
# Executar migrações
python -c "
from src.main import app
from src.models.user import db
with app.app_context():
    db.create_all()
    print('Banco de dados inicializado!')
"

# Popular com dados de exemplo
python src/seed_data.py
```

### 5. Configurar Gunicorn
```bash
# Criar arquivo de configuração do Gunicorn
cat > gunicorn.conf.py << EOF
bind = "127.0.0.1:5000"
workers = 4
worker_class = "sync"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100
timeout = 30
keepalive = 2
preload_app = True
EOF

# Testar Gunicorn
gunicorn -c gunicorn.conf.py src.main:app
```

## Implantação do Frontend

### 1. Build da Aplicação
```bash
cd frontend/dog_tshirts_frontend

# Instalar dependências
npm install

# Configurar variáveis de ambiente para produção
cat > .env.production << EOF
VITE_API_URL=https://seudominio.com/api
EOF

# Build para produção
npm run build
```

### 2. Configurar Nginx
```bash
# Criar configuração do Nginx
sudo cat > /etc/nginx/sites-available/dogshirts << EOF
server {
    listen 80;
    server_name seudominio.com www.seudominio.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://\$server_name\$request_uri;
}

server {
    listen 443 ssl http2;
    server_name seudominio.com www.seudominio.com;
    
    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/seudominio.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/seudominio.com/privkey.pem;
    
    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
    add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;
    
    # Frontend (React)
    location / {
        root /var/www/dogshirts/frontend/dog_tshirts_frontend/dist;
        try_files \$uri \$uri/ /index.html;
        
        # Cache static assets
        location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
            expires 1y;
            add_header Cache-Control "public, immutable";
        }
    }
    
    # Backend API
    location /api {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        
        # CORS headers
        add_header Access-Control-Allow-Origin *;
        add_header Access-Control-Allow-Methods "GET, POST, PUT, DELETE, OPTIONS";
        add_header Access-Control-Allow-Headers "Content-Type, Authorization";
    }
    
    # Health check
    location /health {
        proxy_pass http://127.0.0.1:5000/health;
    }
}
EOF

# Ativar site
sudo ln -s /etc/nginx/sites-available/dogshirts /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## Configuração SSL

### 1. Instalar Certbot
```bash
sudo apt install certbot python3-certbot-nginx
```

### 2. Obter Certificado SSL
```bash
sudo certbot --nginx -d seudominio.com -d www.seudominio.com
```

### 3. Configurar Renovação Automática
```bash
sudo crontab -e
# Adicionar linha:
0 12 * * * /usr/bin/certbot renew --quiet
```

## Gerenciamento de Processos

### 1. Configurar PM2 para Backend
```bash
cd /var/www/dogshirts/backend/dog_tshirts_backend

# Criar arquivo de configuração PM2
cat > ecosystem.config.js << EOF
module.exports = {
  apps: [{
    name: 'dogshirts-api',
    script: 'gunicorn',
    args: '-c gunicorn.conf.py src.main:app',
    cwd: '/var/www/dogshirts/backend/dog_tshirts_backend',
    interpreter: '/var/www/dogshirts/backend/dog_tshirts_backend/venv/bin/python',
    env: {
      NODE_ENV: 'production',
      DATABASE_URL: 'postgresql://dogshirts_user:senha_segura@localhost/dogshirts_db',
      SECRET_KEY: 'sua_chave_secreta_super_segura'
    },
    error_file: '/var/log/dogshirts/api-error.log',
    out_file: '/var/log/dogshirts/api-out.log',
    log_file: '/var/log/dogshirts/api.log',
    instances: 2,
    exec_mode: 'cluster'
  }]
};
EOF

# Criar diretório de logs
sudo mkdir -p /var/log/dogshirts
sudo chown $USER:$USER /var/log/dogshirts

# Iniciar aplicação
pm2 start ecosystem.config.js
pm2 save
pm2 startup
```

## Monitoramento e Logs

### 1. Configurar Logrotate
```bash
sudo cat > /etc/logrotate.d/dogshirts << EOF
/var/log/dogshirts/*.log {
    daily
    missingok
    rotate 52
    compress
    delaycompress
    notifempty
    create 644 $USER $USER
    postrotate
        pm2 reload dogshirts-api
    endscript
}
EOF
```

### 2. Monitoramento com PM2
```bash
# Visualizar status
pm2 status

# Visualizar logs
pm2 logs dogshirts-api

# Monitoramento em tempo real
pm2 monit
```

## Backup e Recuperação

### 1. Backup do Banco de Dados
```bash
# Criar script de backup
cat > /usr/local/bin/backup-dogshirts.sh << EOF
#!/bin/bash
BACKUP_DIR="/var/backups/dogshirts"
DATE=\$(date +"%Y%m%d_%H%M%S")

mkdir -p \$BACKUP_DIR

# Backup do banco
pg_dump -h localhost -U dogshirts_user dogshirts_db > \$BACKUP_DIR/db_\$DATE.sql

# Backup dos arquivos
tar -czf \$BACKUP_DIR/files_\$DATE.tar.gz /var/www/dogshirts

# Manter apenas últimos 7 backups
find \$BACKUP_DIR -name "*.sql" -mtime +7 -delete
find \$BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "Backup concluído: \$DATE"
EOF

chmod +x /usr/local/bin/backup-dogshirts.sh

# Agendar backup diário
sudo crontab -e
# Adicionar linha:
0 2 * * * /usr/local/bin/backup-dogshirts.sh
```

### 2. Restauração
```bash
# Restaurar banco de dados
psql -h localhost -U dogshirts_user dogshirts_db < backup_file.sql

# Restaurar arquivos
tar -xzf backup_files.tar.gz -C /
```

## Otimizações de Performance

### 1. Configuração do PostgreSQL
```bash
sudo nano /etc/postgresql/13/main/postgresql.conf

# Ajustar configurações:
shared_buffers = 256MB
effective_cache_size = 1GB
maintenance_work_mem = 64MB
checkpoint_completion_target = 0.9
wal_buffers = 16MB
default_statistics_target = 100
random_page_cost = 1.1
effective_io_concurrency = 200

sudo systemctl restart postgresql
```

### 2. Cache com Redis (Opcional)
```bash
# Instalar Redis
sudo apt install redis-server

# Configurar Redis
sudo nano /etc/redis/redis.conf
# Ajustar: maxmemory 256mb
# Ajustar: maxmemory-policy allkeys-lru

sudo systemctl restart redis-server
```

## Segurança

### 1. Firewall
```bash
# Configurar UFW
sudo ufw allow ssh
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

### 2. Fail2Ban
```bash
# Instalar Fail2Ban
sudo apt install fail2ban

# Configurar para Nginx
sudo cat > /etc/fail2ban/jail.local << EOF
[nginx-http-auth]
enabled = true

[nginx-noscript]
enabled = true

[nginx-badbots]
enabled = true

[nginx-noproxy]
enabled = true
EOF

sudo systemctl restart fail2ban
```

## Comandos Úteis

### Gerenciamento da Aplicação
```bash
# Reiniciar backend
pm2 restart dogshirts-api

# Atualizar código
cd /var/www/dogshirts
git pull origin main

# Rebuild frontend
cd frontend/dog_tshirts_frontend
npm run build

# Reiniciar Nginx
sudo systemctl reload nginx

# Ver logs em tempo real
pm2 logs dogshirts-api --lines 100
```

### Monitoramento
```bash
# Status dos serviços
sudo systemctl status nginx postgresql redis-server

# Uso de recursos
htop
df -h
free -h

# Conexões de rede
netstat -tulpn | grep :443
netstat -tulpn | grep :5000
```

## Troubleshooting

### Problemas Comuns

#### 1. Erro 502 Bad Gateway
```bash
# Verificar se backend está rodando
pm2 status
curl http://localhost:5000/health

# Verificar logs
pm2 logs dogshirts-api
sudo tail -f /var/log/nginx/error.log
```

#### 2. Erro de Conexão com Banco
```bash
# Verificar PostgreSQL
sudo systemctl status postgresql
sudo -u postgres psql -c "\l"

# Testar conexão
psql -h localhost -U dogshirts_user dogshirts_db -c "SELECT 1;"
```

#### 3. Problemas de Permissão
```bash
# Ajustar permissões
sudo chown -R www-data:www-data /var/www/dogshirts/frontend/dog_tshirts_frontend/dist
sudo chmod -R 755 /var/www/dogshirts
```

## Checklist de Implantação

### Pré-Implantação
- [ ] Servidor configurado e atualizado
- [ ] Dependências instaladas
- [ ] Banco de dados criado e configurado
- [ ] SSL certificado obtido
- [ ] Backup inicial realizado

### Implantação
- [ ] Código clonado e configurado
- [ ] Backend configurado e testado
- [ ] Frontend buildado e servido
- [ ] Nginx configurado e testado
- [ ] PM2 configurado e rodando
- [ ] Logs configurados

### Pós-Implantação
- [ ] Testes de funcionalidade realizados
- [ ] Monitoramento configurado
- [ ] Backups agendados
- [ ] Segurança configurada
- [ ] Documentação atualizada

## Conclusão

Este guia fornece todas as instruções necessárias para implantar o e-commerce DogShirts em produção. Siga os passos cuidadosamente e teste cada etapa antes de prosseguir.

Para suporte adicional, consulte a documentação técnica ou entre em contato com a equipe de desenvolvimento.

