# 🐕 E-commerce Dog T-Shirts - Documentação Técnica

Um e-commerce completo para venda de camisetas com temas de cachorros, desenvolvido com React (frontend) e Flask (backend).

## 🏗️ Arquitetura do Sistema

### Visão Geral
```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (React)                       │
├─────────────────────────────────────────────────────────────┤
│  Components  │  Pages  │  Services  │  Hooks  │  Utils   │
└─────────────────────────┬───────────────────────────────────┘
                          │ HTTP/REST API
┌─────────────────────────┴───────────────────────────────────┐
│                    Backend (Flask)                          │
├─────────────────────────────────────────────────────────────┤
│  Routes  │  Models  │  Services  │  Utils  │  Config    │
└─────────────────────────┬───────────────────────────────────┘
                          │ ORM/SQL
┌─────────────────────────┴───────────────────────────────────┐
│                  Database (SQLite/PostgreSQL)              │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Stack Tecnológica

### Frontend - React 18 + Vite
- **React 18.2.0** - Biblioteca para interfaces reativas
- **Vite 5.0.0** - Build tool ultra-rápida
- **Shadcn/UI** - Componentes modernos e acessíveis
- **Tailwind CSS 3.3.0** - Framework CSS utilitário
- **Axios 1.6.0** - Cliente HTTP para APIs
- **React Router DOM 6.20.0** - Roteamento client-side
- **Lucide React 0.294.0** - Ícones SVG otimizados

### Backend - Flask + SQLAlchemy
- **Flask 3.1.1** - Microframework web Python
- **Flask-CORS 6.0.0** - Suporte a CORS
- **Flask-SQLAlchemy 3.1.1** - Integração ORM
- **SQLAlchemy 2.0.41** - ORM robusto e flexível
- **PostgreSQL/SQLite** - Banco de dados relacional
- **PyJWT 2.8.0** - Autenticação JWT (implementação futura)
- **Marshmallow 3.21.1** - Serialização e validação de dados

### Ferramentas de Desenvolvimento
- **ESLint 8.55.0** - Linting de código JavaScript
- **Prettier 3.1.0** - Formatação automática
- **Pytest 8.0.0** - Framework de testes Python
- **Git** - Controle de versão
- **VS Code** - Editor com extensões recomendadas

## 📋 Funcionalidades

✅ **Catálogo de Produtos**
- Visualização de produtos com imagens e descrições
- Filtros por categoria e preço
- Sistema de pesquisa

✅ **Carrinho de Compras**
- Adicionar/remover produtos
- Atualizar quantidades
- Calcular subtotal

✅ **Sistema de Checkout**
- Formulário de dados do cliente
- Cálculo de frete por região (Brasil)
- Confirmação de pedido

✅ **Cálculo de Frete**
- Sistema de cálculo por regiões do Brasil
- Integração com API de correios (pendente)
- Valores de frete dinâmicos

✅ **Design Responsivo**
- Interface adaptável para mobile e desktop
- Componentes modernos com Shadcn/UI
- Experiência de usuário otimizada

## 🛠️ Configuração e Instalação Detalhada

### 📋 Pré-requisitos
- **Node.js**: 18.0.0 ou superior
- **Python**: 3.9 ou superior  
- **PostgreSQL**: 13+ (ou SQLite para desenvolvimento)
- **Git**: Para controle de versão
- **VS Code**: Editor recomendado com extensões

### 🔧 Configuração do Ambiente

#### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/ecommerce-dog-tshirts.git
cd ecommerce-dog-tshirts
```

#### 2. Backend (Flask) - Configuração Completa
```bash
# Entrar no diretório do backend
cd backend/dog_tshirts_backend

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente (criar .env)
cp .env.example .env
# Editar .env com suas configurações

# Inicializar banco de dados
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Popular banco com dados de teste
python scripts/seed_database.py

# Iniciar servidor de desenvolvimento
python src/main.py
```

#### 3. Frontend (React) - Configuração Completa
```bash
# Entrar no diretório do frontend
cd frontend/dog_tshirts_frontend

# Instalar dependências
npm install
# ou
pnpm install

# Configurar variáveis de ambiente
cp .env.example .env.local
# Editar .env.local com URL da API

# Executar em modo desenvolvimento
npm run dev

# Build para produção
npm run build

# Executar testes
npm run test

# Linting e formatação
npm run lint
npm run format
```

### 📁 Estrutura de Arquivos de Configuração

#### Backend (.env)
```env
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=sua-chave-secreta-aqui
DATABASE_URL=sqlite:///dogshirts.db
# ou
DATABASE_URL=postgresql://user:password@localhost:5432/dogshirts
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

#### Frontend (.env.local)
```env
VITE_API_URL=http://localhost:5000/api
VITE_APP_NAME=DogShirts E-commerce
VITE_ENVIRONMENT=development
```

## 📁 Estrutura do Projeto

```
ecommerce-dog-tshirts/
├── backend/
│   └── dog_tshirts_backend/
│       ├── src/
│       │   ├── main.py          # API Flask
│       │   ├── models.py        # Modelos de dados
│       │   ├── routes/          # Rotas da API
│       │   └── services/        # Lógica de negócio
│       └── requirements.txt
├── frontend/
│   └── dog_tshirts_frontend/
│       ├── src/
│       │   ├── components/      # Componentes React
│       │   ├── pages/           # Páginas da aplicação
│       │   ├── services/        # Serviços de API
│       │   └── hooks/           # Hooks customizados
│       └── package.json
├── design_assets/               # Imagens e mockups
└── docs/                       # Documentação
```

## 🔧 API Endpoints - Documentação Completa

### 📦 Produtos
```http
GET /api/products
```
**Descrição**: Lista todos os produtos disponíveis
**Parâmetros**: 
- `search` (opcional): Busca por nome ou descrição
- `category` (opcional): Filtrar por categoria
- `limit` (opcional): Limitar resultados (default: 50)

**Resposta de Sucesso**:
```json
{
  "products": [
    {
      "id": 1,
      "name": "Camiseta Golden Retriever",
      "description": "Camiseta 100% algodão com estampa de Golden Retriever",
      "price": 89.90,
      "image_url": "/images/golden-retriever.jpg",
      "sizes": ["P", "M", "G", "GG"],
      "colors": ["Branco", "Preto", "Cinza"],
      "in_stock": true
    }
  ],
  "total": 25,
  "page": 1,
  "limit": 50
}
```

```http
GET /api/products/:id
```
**Descrição**: Obter detalhes de um produto específico
**Parâmetros**: `id` (obrigatório) - ID do produto

### 🛒 Carrinho
```http
POST /api/cart/add
```
**Descrição**: Adicionar item ao carrinho
**Body**:
```json
{
  "product_id": 1,
  "quantity": 2,
  "size": "M",
  "color": "Branco"
}
```

```http
POST /api/cart/calculate
```
**Descrição**: Calcular frete e total do carrinho
**Body**:
```json
{
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    }
  ],
  "zip_code": "01310-100"
}
```
**Resposta**:
```json
{
  "subtotal": 179.80,
  "shipping": 15.90,
  "total": 195.70,
  "shipping_estimate": "3-5 dias úteis"
}
```

### 📦 Pedidos
```http
POST /api/orders
```
**Descrição**: Criar novo pedido
**Body**:
```json
{
  "customer": {
    "name": "João Silva",
    "email": "joao@example.com",
    "phone": "11999999999",
    "address": {
      "street": "Rua Exemplo, 123",
      "neighborhood": "Centro",
      "city": "São Paulo",
      "state": "SP",
      "zip_code": "01310-100"
    }
  },
  "items": [
    {
      "product_id": 1,
      "quantity": 2,
      "size": "M",
      "color": "Branco"
    }
  ],
  "payment_method": "credit_card",
  "installments": 2
}
```

## 🗄️ Modelo de Dados (Database Schema)

### Tabela `products`
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    image_url VARCHAR(500),
    category VARCHAR(100),
    sizes JSON, -- ["P", "M", "G", "GG"]
    colors JSON, -- ["Branco", "Preto", "Cinza"]
    in_stock BOOLEAN DEFAULT TRUE,
    stock_quantity INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Tabela `orders`
```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name VARCHAR(255) NOT NULL,
    customer_email VARCHAR(255) NOT NULL,
    customer_phone VARCHAR(20),
    shipping_address TEXT NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    shipping DECIMAL(10,2) NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    payment_method VARCHAR(50),
    payment_status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Tabela `order_items`
```sql
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    size VARCHAR(10),
    color VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Tabela `shipping_rates`
```sql
CREATE TABLE shipping_rates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    region VARCHAR(100) NOT NULL,
    state VARCHAR(2),
    base_rate DECIMAL(10,2) NOT NULL,
    per_kg_rate DECIMAL(10,2),
    estimated_days VARCHAR(50),
    active BOOLEAN DEFAULT TRUE
);
```

## 🔐 Segurança e Validação

### Validações Implementadas
- **CORS**: Configurado para aceitar apenas origens específicas
- **Input Validation**: Todos os inputs são validados antes de processamento
- **SQL Injection**: Protegido pelo ORM SQLAlchemy
- **Rate Limiting**: Implementação futura com Flask-Limiter

### Próximas Implementações de Segurança
- **JWT Authentication**: Para proteger endpoints administrativos
- **HTTPS Enforcement**: Redirecionamento automático para HTTPS
- **Input Sanitization**: Limpeza de dados de entrada
- **API Key Management**: Para integrações externas

## 🎯 Próximas Funcionalidades

- [ ] **Autenticação JWT** - Sistema de login/cadastro de usuários
- [ ] **Validação de CEP** - Integração com API dos Correios
- [ ] **Pagamento** - Integração com gateway de pagamento
- [ ] **Painel Admin** - Gerenciamento de produtos e pedidos
- [ ] **Avaliações** - Sistema de avaliação de produtos
- [ ] **Favoritos** - Lista de desejos dos usuários

## 🎨 Design

O projeto inclui:
- Mockups de camisetas com diferentes raças de cachorros
- Design system com cores e tipografia
- Protótipo do dashboard administrativo
- Imagens de produtos em alta qualidade

## 📄 Documentação Completa

- [Guia de Deploy](deployment_guide.md) - Instruções para deploy em produção
- [Guia de Design](design_guide.md) - Especificações visuais e UX
- [Plano de Testes](test_plan.md) - Estratégias de teste
- [Entregáveis](DELIVERABLES.md) - Lista de funcionalidades implementadas

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 📞 Contato

Seu Nome - [@seu_twitter](https://twitter.com/seu_twitter) - email@exemplo.com

Link do Projeto: [https://github.com/seu-usuario/ecommerce-dog-tshirts](https://github.com/seu-usuario/ecommerce-dog-tshirts)

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!