# 📝 Notas de Implementação

## 📋 Visão Geral
Este documento contém notas técnicas importantes sobre a implementação do projeto E-commerce de Camisetas para Cães.

## 🔧 Configurações Importantes

### Backend - Flask
```bash
# Variáveis de ambiente necessárias
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=1
DATABASE_URL=sqlite:///dog_tshirts.db
SECRET_KEY=sua-chave-secreta-aqui

# Instalação de dependências
pip install -r requirements.txt

# Inicialização do banco de dados
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Executar servidor de desenvolvimento
flask run --host=0.0.0.0 --port=5000
```

### Frontend - React + Vite
```bash
# Variáveis de ambiente necessárias
VITE_API_URL=http://localhost:5000/api
VITE_STRIPE_PUBLIC_KEY=sua-chave-stripe-publica

# Instalação de dependências
npm install

# Executar servidor de desenvolvimento
npm run dev

# Build para produção
npm run build

# Preview do build
npm run preview
```

## 🏗️ Estrutura de Diretórios

```
ecommerce-dog-tshirts/
├── backend/
│   ├── dog_tshirts_backend/
│   │   ├── app.py              # Aplicação principal Flask
│   │   ├── models.py           # Modelos SQLAlchemy
│   │   ├── routes/             # Rotas da API
│   │   │   ├── products.py     # CRUD de produtos
│   │   │   ├── orders.py       # Gestão de pedidos
│   │   │   ├── shipping.py     # Cálculo de frete
│   │   │   └── auth.py         # Autenticação (futuro)
│   │   ├── utils/              # Utilitários
│   │   │   ├── shipping.py    # Lógica de frete
│   │   │   └── validation.py  # Validações customizadas
│   │   ├── config.py           # Configurações
│   │   └── requirements.txt    # Dependências Python
│   └── tests/                  # Testes unitários
├── frontend/
│   └── dog_tshirts_frontend/
│       ├── src/
│       │   ├── components/     # Componentes React
│       │   │   ├── ui/        # Componentes UI (shadcn/ui)
│       │   │   ├── products/  # Componentes de produtos
│       │   │   ├── cart/      # Componentes do carrinho
│       │   │   └── layout/    # Layout principal
│       │   ├── pages/          # Páginas da aplicação
│       │   ├── hooks/          # Custom hooks
│       │   ├── context/        # Context API
│       │   ├── services/       # Serviços API
│       │   ├── utils/          # Utilitários
│       │   └── assets/         # Assets estáticos
│       ├── public/             # Arquivos públicos
│       └── package.json        # Dependências Node.js
├── docs/                       # Documentação
├── design/                     # Assets de design
└── README.md                   # Documentação principal
```

## 🔐 Segurança

### Validações Implementadas
```python
# Validação de CEP (backend/utils/validation.py)
def validate_zip_code(zip_code):
    """Valida formato do CEP brasileiro"""
    pattern = r'^\d{5}-?\d{3}$'
    return re.match(pattern, zip_code) is not None

# Validação de email
def validate_email(email):
    """Valida formato de email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Validação de telefone
def validate_phone(phone):
    """Valida formato de telefone brasileiro"""
    pattern = r'^\(?\d{2}\)?\s?\d{4,5}-?\d{4}$'
    return re.match(pattern, phone) is not None
```

### CORS Configuration
```python
# backend/config.py
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",  # Vite default
    "https://seu-dominio.com"
]

CORS_ALLOW_HEADERS = [
    "Content-Type",
    "Authorization",
    "X-Requested-With"
]
```

## 📦 Gestão de Estado

### Context API (Frontend)
```javascript
// src/context/CartContext.jsx
import { createContext, useContext, useReducer } from 'react';

const CartContext = createContext();

const cartReducer = (state, action) => {
  switch (action.type) {
    case 'ADD_ITEM':
      return {
        ...state,
        items: [...state.items, action.payload]
      };
    case 'REMOVE_ITEM':
      return {
        ...state,
        items: state.items.filter(item => item.id !== action.payload)
      };
    case 'UPDATE_QUANTITY':
      return {
        ...state,
        items: state.items.map(item =>
          item.id === action.payload.id
            ? { ...item, quantity: action.payload.quantity }
            : item
        )
      };
    case 'CLEAR_CART':
      return { ...state, items: [] };
    default:
      return state;
  }
};

export const CartProvider = ({ children }) => {
  const [state, dispatch] = useReducer(cartReducer, { items: [] });
  
  return (
    <CartContext.Provider value={{ state, dispatch }}>
      {children}
    </CartContext.Provider>
  );
};
```

## 🚚 Cálculo de Frete

### Algoritmo de Regiões
```python
# backend/utils/shipping.py
class ShippingCalculator:
    REGIONS = {
        'sudeste': ['SP', 'RJ', 'MG', 'ES'],
        'sul': ['PR', 'SC', 'RS'],
        'norte': ['AM', 'AC', 'RR', 'RO', 'AP', 'TO', 'PA'],
        'nordeste': ['MA', 'PI', 'CE', 'RN', 'PB', 'PE', 'AL', 'SE', 'BA'],
        'centro-oeste': ['MT', 'MS', 'GO', 'DF']
    }
    
    BASE_RATES = {
        'sudeste': 15.00,
        'sul': 18.00,
        'norte': 35.00,
        'nordeste': 25.00,
        'centro-oeste': 22.00
    }
    
    def calculate_shipping(self, zip_code, items):
        state = self.get_state_by_zip(zip_code)
        region = self.get_region_by_state(state)
        base_rate = self.BASE_RATES[region]
        weight_factor = self.calculate_weight_factor(items)
        
        return {
            'base_rate': base_rate,
            'weight_factor': weight_factor,
            'total': base_rate * weight_factor,
            'estimated_days': self.get_estimated_days(region)
        }
```

## 🧪 Testes

### Testes de API (Backend)
```python
# tests/test_products.py
import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_products(client):
    """Testa endpoint de listagem de produtos"""
    response = client.get('/api/products')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_create_order(client):
    """Testa criação de pedido"""
    order_data = {
        'customer_name': 'João Silva',
        'customer_email': 'joao@example.com',
        'customer_phone': '11999999999',
        'zip_code': '01310-100',
        'items': [
            {'product_id': 1, 'quantity': 2, 'size': 'P'}
        ],
        'payment_method': 'credit_card'
    }
    
    response = client.post('/api/orders', json=order_data)
    assert response.status_code == 201
    assert 'order_id' in response.json
```

### Testes de Componentes (Frontend)
```javascript
// src/components/__tests__/ProductCard.test.jsx
import { render, screen, fireEvent } from '@testing-library/react';
import ProductCard from '../ProductCard';

test('renderiza informações do produto', () => {
  const product = {
    id: 1,
    name: 'Camiseta Dog Style',
    price: 89.90,
    image: '/images/product1.jpg'
  };
  
  render(<ProductCard product={product} />);
  
  expect(screen.getByText('Camiseta Dog Style')).toBeInTheDocument();
  expect(screen.getByText('R$ 89,90')).toBeInTheDocument();
});

test('adiciona produto ao carrinho', () => {
  const mockAddToCart = jest.fn();
  const product = { id: 1, name: 'Camiseta Dog Style', price: 89.90 };
  
  render(
    <CartProvider>
      <ProductCard product={product} onAddToCart={mockAddToCart} />
    </CartProvider>
  );
  
  fireEvent.click(screen.getByText('Adicionar ao Carrinho'));
  expect(mockAddToCart).toHaveBeenCalledWith(product);
});
```

## 🚀 Deployment

### Backend (Heroku/PythonAnywhere)
```bash
# Procfile para Heroku
web: gunicorn app:app

# runtime.txt
python-3.11.0

# requirements.txt (incluir gunicorn)
gunicorn==21.2.0
```

### Frontend (Netlify/Vercel)
```json
// vercel.json
{
  "builds": [
    {
      "src": "package.json",
      "use": "@vercel/static-build",
      "config": {
        "distDir": "dist"
      }
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/index.html"
    }
  ]
}
```

## 📋 Checklist de Qualidade

### Antes de Fazer Deploy
- [ ] Todos os testes passando
- [ ] Código revisado (code review)
- [ ] Documentação atualizada
- [ ] Variáveis de ambiente configuradas
- [ ] Logs e monitoramento configurados
- [ ] Backup do banco de dados configurado
- [ ] SSL/TLS habilitado
- [ ] Rate limiting implementado
- [ ] CORS configurado corretamente
- [ ] Secrets não commitados

### Performance
- [ ] Imagens otimizadas (WebP)
- [ ] Bundle size minimizado
- [ ] Lazy loading implementado
- [ ] Cache headers configurados
- [ ] CDN configurado
- [ ] Service Worker implementado

## 🔍 Debugging

### Comandos Úteis
```bash
# Flask
flask routes                    # Listar todas as rotas
flask shell                     # Shell interativo
flask db history                # Histórico de migrações

# React
npm run build -- --analyze      # Análise do bundle
npm audit                       # Verificar vulnerabilidades
npm outdated                    # Verificar dependências desatualizadas

# Git
git log --oneline --graph      # Histórico visual
git diff --name-only HEAD~1     # Arquivos alterados no último commit
```

## 📞 Suporte

### Problemas Comuns
1. **CORS errors**: Verificar configuração do Flask-CORS
2. **Module not found**: Verificar imports e case sensitivity
3. **Database locked**: SQLite não suporta múltiplas conexões simultâneas
4. **Build failed**: Verificar versões de Node.js e dependências

### Contatos
- **Desenvolvedor Principal**: [Seu Nome]
- **Email**: seu.email@example.com
- **LinkedIn**: linkedin.com/in/seu-perfil
- **GitHub**: github.com/seu-usuario

---

**Última atualização**: $(date +%Y-%m-%d)
**Versão**: 1.0.0